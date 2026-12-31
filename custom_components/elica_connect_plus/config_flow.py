# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Setup and options dialogs."""

import logging
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any

from homeassistant.config_entries import (
    ConfigEntryState,
    ConfigFlow,
    ConfigFlowResult,
    OptionsFlow,
    OptionsFlowWithReload,
)
from homeassistant.const import CONF_EMAIL, CONF_PASSWORD
from homeassistant.core import callback
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.selector import (
    BooleanSelector,
    NumberSelector,
    NumberSelectorConfig,
    NumberSelectorMode,
    SelectOptionDict,
    SelectSelector,
    SelectSelectorConfig,
    SelectSelectorMode,
    TextSelector,
    TextSelectorConfig,
    TextSelectorType,
)

from .const import (
    CONF_DEVICE_ID,
    CONF_DEVICE_NAME,
    DEFAULT_MQTT_HOST,
    DEFAULT_MQTT_PORT,
    DOMAIN,
    GITHUB_REPOSITORY,
    OPT_AUTO_FEATURES,
    OPT_CAP_AIR_QUALITY,
    OPT_CAP_AMBIENT_BRIGHTNESS,
    OPT_CAP_AMBIENT_COLOR,
    OPT_CAP_LIGHT_COLOR,
    OPT_CAP_SPEED_TIMER,
    OPT_CAP_TIMER,
    OPT_CHECK_RELEASES,
    OPT_DISCOVERY_MODE,
    OPT_FAN_AUTO_VALUE,
    OPT_LANGUAGE,
    OPT_MQTT_HOST,
    OPT_MQTT_PORT,
    OPT_SPEED_TEXT_SENSOR,
)
from .coordinator import ElicaConfigEntry
from .elica_api import CloudClient, ElicaAuthError, ElicaError, Hood, Session
from .localization import AUTOMATIC, LANGUAGES, language_choice, localized_key
from .problem_report import async_report_content, download_link, issue_address

if TYPE_CHECKING:
    # From 2026.10 Home Assistant serves this library under the old name.
    import probatio as vol
else:
    import voluptuous as vol

_LOGGER = logging.getLogger(__name__)


def _number(low: int, high: int) -> Any:
    field = NumberSelectorConfig(min=low, max=high, step=1, mode=NumberSelectorMode.BOX)
    return vol.All(NumberSelector(field), vol.Coerce(int))


# Pages of the options: option, value when missing, field; in the order of the menu.
PAGES: dict[str, tuple[tuple[str, Any, Any], ...]] = {
    "functions": (
        (OPT_AUTO_FEATURES, False, BooleanSelector()),
        (OPT_SPEED_TEXT_SENSOR, False, BooleanSelector()),
    ),
    "codes": (
        (OPT_CAP_AIR_QUALITY, 0, _number(0, 999)),
        (OPT_FAN_AUTO_VALUE, 0, _number(0, 999)),
        (OPT_CAP_LIGHT_COLOR, 0, _number(0, 999)),
        (OPT_CAP_AMBIENT_BRIGHTNESS, 0, _number(0, 999)),
        (OPT_CAP_AMBIENT_COLOR, 0, _number(0, 999)),
        (OPT_CAP_TIMER, 0, _number(0, 999)),
        (OPT_CAP_SPEED_TIMER, 0, _number(0, 999)),
    ),
    "connection": (
        (OPT_MQTT_HOST, DEFAULT_MQTT_HOST, TextSelector()),
        (OPT_MQTT_PORT, DEFAULT_MQTT_PORT, _number(1, 65535)),
    ),
    "release_check": ((OPT_CHECK_RELEASES, True, BooleanSelector()),),
    "discovery": ((OPT_DISCOVERY_MODE, False, BooleanSelector()),),
}
MENU = ["functions", "codes", "connection", "language", "release_check", "support"]
SUPPORT_MENU = ["report", "discovery"]
CONF_DESCRIPTION = "description"
CONF_CONTENT = "content"


def _account_form(email: str) -> vol.Schema:
    return vol.Schema(
        {
            vol.Required(CONF_EMAIL, default=email): TextSelector(
                TextSelectorConfig(type=TextSelectorType.EMAIL, autocomplete="username")
            ),
            vol.Required(CONF_PASSWORD): TextSelector(
                TextSelectorConfig(type=TextSelectorType.PASSWORD, autocomplete="current-password")
            ),
        }
    )


class ElicaConfigFlow(ConfigFlow, domain=DOMAIN):
    """One entry for each hood of the account.

    A hood seen in the home network starts the user step, only while no hood is
    set up: the cloud does not tell the network address, so it could be the same.
    Home Assistant does this by itself for the rule in the manifest.
    """

    VERSION = 1
    MINOR_VERSION = 2

    def __init__(self) -> None:
        self._account: dict[str, str] = {}
        self._hoods: dict[str, Hood] = {}

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: ElicaConfigEntry) -> OptionsFlow:
        """Open the options."""
        return ElicaOptionsFlow()

    async def _read_account(self, account: dict[str, str]) -> str | None:
        """Read the hoods; return the name of the error, if any."""
        session = Session(
            async_get_clientsession(self.hass), account[CONF_EMAIL], account[CONF_PASSWORD]
        )
        try:
            await session.login()
            hoods = await CloudClient(session).devices()
        except ElicaAuthError:
            return "invalid_auth"
        except ElicaError:
            return "cannot_connect"
        except Exception:
            _LOGGER.exception("The Elica account could not be read")
            return "unknown"
        self._account = account
        self._hoods = {hood.id: hood for hood in hoods}
        return None

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        """Ask for the account."""
        errors = {}
        if user_input is not None:
            error = await self._read_account(user_input)
            if error is None and not self._hoods:
                error = "no_devices"
            if error is None:
                if len(self._hoods) > 1:
                    return await self.async_step_select_device()
                return await self._add(next(iter(self._hoods.values())))
            errors["base"] = error
        email = (user_input or {}).get(CONF_EMAIL, "")
        return self.async_show_form(
            step_id="user", data_schema=_account_form(email), errors=errors
        )

    async def async_step_select_device(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Choose among several hoods."""
        if user_input is not None:
            return await self._add(self._hoods[user_input[CONF_DEVICE_ID]])
        choices = [SelectOptionDict(value=h.id, label=h.name) for h in self._hoods.values()]
        schema = vol.Schema(
            {vol.Required(CONF_DEVICE_ID): SelectSelector(SelectSelectorConfig(options=choices))}
        )
        return self.async_show_form(step_id="select_device", data_schema=schema)

    async def _add(self, hood: Hood) -> ConfigFlowResult:
        await self.async_set_unique_id(hood.id)
        self._abort_if_unique_id_configured()
        return self.async_create_entry(
            title=hood.name,
            data={**self._account, CONF_DEVICE_ID: hood.id, CONF_DEVICE_NAME: hood.name},
            options={OPT_AUTO_FEATURES: True},
        )

    async def async_step_reauth(self, entry_data: Mapping[str, Any]) -> ConfigFlowResult:
        """Start when the cloud refuses the account."""
        return await self.async_step_reauth_confirm()

    async def async_step_reauth_confirm(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Ask for the new password."""
        return await self._change_account(
            "reauth_confirm", "reauth_successful", self._get_reauth_entry(), user_input
        )

    async def async_step_reconfigure(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Change the account of a hood when the user wants."""
        return await self._change_account(
            "reconfigure", "reconfigure_successful", self._get_reconfigure_entry(), user_input
        )

    async def _change_account(
        self, step_id: str, done: str, entry: ElicaConfigEntry, user_input: dict[str, Any] | None
    ) -> ConfigFlowResult:
        """Accept an account only if it owns the hood of the entry."""
        errors = {}
        if user_input is not None:
            error = await self._read_account(user_input)
            if error is None and entry.data[CONF_DEVICE_ID] not in self._hoods:
                error = "other_account"
            if error is None:
                return self.async_update_reload_and_abort(
                    entry, data_updates=user_input, reason=localized_key(done, entry.options)
                )
            errors["base"] = localized_key(error, entry.options)
        return self.async_show_form(
            step_id=localized_key(step_id, entry.options),
            data_schema=_account_form(entry.data[CONF_EMAIL]),
            errors=errors,
        )


class ElicaOptionsFlow(OptionsFlowWithReload):
    """A menu of pages; each one saves its own options and keeps the others."""

    _description = ""

    def _key(self, key: str) -> str:
        return localized_key(key, self.config_entry.options)

    async def async_step_init(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        """Show the menu."""
        return self.async_show_menu(step_id=self._key("init"), menu_options=MENU)

    async def _page(self, page: str, user_input: dict[str, Any] | None) -> ConfigFlowResult:
        current = self.config_entry.options
        if user_input is not None:
            # The dialog does not send an emptied field: it goes back to its first value.
            sent = {option: value for option, value in user_input.items() if value != ""}
            first = {option: missing for option, missing, _ in PAGES[page]}
            return self.async_create_entry(data={**current, **first, **sent})
        schema = {}
        for option, missing, field in PAGES[page]:
            value = current.get(option, missing)
            if isinstance(missing, bool):
                key = vol.Optional(option, default=value)
            else:
                key = vol.Optional(option, description={"suggested_value": value})
            schema[key] = field
        return self.async_show_form(step_id=self._key(page), data_schema=vol.Schema(schema))

    async def async_step_functions(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Functions of the hood."""
        return await self._page("functions", user_input)

    async def async_step_codes(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        """Codes of the functions."""
        return await self._page("codes", user_input)

    async def async_step_connection(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Connection to the cloud."""
        return await self._page("connection", user_input)

    async def async_step_release_check(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Notice of new versions."""
        return await self._page("release_check", user_input)

    async def async_step_support(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Show what helps to solve a problem."""
        return self.async_show_menu(step_id=self._key("support"), menu_options=SUPPORT_MENU)

    async def async_step_discovery(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Search of the codes."""
        return await self._page("discovery", user_input)

    def _not_loaded(self) -> ConfigFlowResult:
        issues = f"https://github.com/{GITHUB_REPOSITORY}/issues/new/choose"
        return self.async_abort(
            reason=self._key("not_loaded"), description_placeholders={"issues": issues}
        )

    async def async_step_report(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Describe a problem."""
        entry: ElicaConfigEntry = self.config_entry
        if entry.state is not ConfigEntryState.LOADED:
            return self._not_loaded()
        errors, text = {}, ""
        if user_input is not None:
            text = user_input[CONF_DESCRIPTION]
            if not text.strip():
                errors[CONF_DESCRIPTION] = self._key("no_description")
            elif issue_address(self.hass, entry, text) is None:
                errors[CONF_DESCRIPTION] = self._key("description_too_long")
            else:
                self._description = text
                return await self.async_step_report_content()
        field = vol.Required(CONF_DESCRIPTION, description={"suggested_value": text})
        schema = vol.Schema({field: TextSelector(TextSelectorConfig(multiline=True))})
        return self.async_show_form(
            step_id=self._key("report"), data_schema=schema, errors=errors, last_step=False
        )

    async def async_step_report_content(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Show what the file holds, before it is downloaded."""
        if user_input is not None:
            return await self.async_step_report_ready()
        entry: ElicaConfigEntry = self.config_entry
        if entry.state is not ConfigEntryState.LOADED:
            return self._not_loaded()
        content = await async_report_content(self.hass, entry)
        field = vol.Optional(CONF_CONTENT, description={"suggested_value": content})
        schema = vol.Schema(
            {field: TextSelector(TextSelectorConfig(multiline=True, read_only=True))}
        )
        return self.async_show_form(
            step_id=self._key("report_content"), data_schema=schema, last_step=False
        )

    async def async_step_report_ready(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Show what to do on GitHub. Nothing is sent and nothing is saved.

        The script of the settings closes the window at the last button. Without it Home Assistant
        gets the same options back, and says that they are saved.
        """
        entry: ElicaConfigEntry = self.config_entry
        if user_input is not None:
            return self.async_create_entry(data=dict(entry.options))
        if entry.state is not ConfigEntryState.LOADED:
            return self._not_loaded()
        return self.async_show_form(
            step_id=self._key("report_ready"),
            data_schema=vol.Schema({}),
            description_placeholders={
                "file": download_link(self.hass, entry),
                "issue": issue_address(self.hass, entry, self._description) or "",
            },
        )

    async def async_step_language(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Language of names, states and messages."""
        current = self.config_entry.options
        if user_input is not None:
            return self.async_create_entry(data={**current, **user_input})
        languages = SelectSelectorConfig(
            options=[AUTOMATIC, *LANGUAGES],
            mode=SelectSelectorMode.DROPDOWN,
            translation_key=self._key(OPT_LANGUAGE),
        )
        field = vol.Required(OPT_LANGUAGE, default=language_choice(current))
        schema = vol.Schema({field: SelectSelector(languages)})
        return self.async_show_form(step_id=self._key("language"), data_schema=schema)


# A page in a fixed language has its own step ID, and answers to the same method.
for _language in LANGUAGES:
    for _flow, _steps in (
        (ElicaConfigFlow, ("reauth_confirm", "reconfigure")),
        (ElicaOptionsFlow, ("init", *MENU, *SUPPORT_MENU, "report_content", "report_ready")),
    ):
        for _step in _steps:
            _method = f"async_step_{_step}"
            setattr(_flow, f"{_method}_lang_{_language}", getattr(_flow, _method))

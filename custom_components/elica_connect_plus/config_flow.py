# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Setup and options dialogs."""

import logging
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any

from homeassistant.config_entries import (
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
    OPT_AGGRESSIVE_KEEPALIVE,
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
    OPT_MQTT_HOST,
    OPT_MQTT_PORT,
    OPT_SPEED_TEXT_SENSOR,
)
from .coordinator import ElicaConfigEntry
from .elica_api import CloudClient, ElicaAuthError, ElicaConnectionError, Hood, Session

if TYPE_CHECKING:
    # From 2026.10 Home Assistant serves this library under the old name.
    import probatio as vol
else:
    import voluptuous as vol

_LOGGER = logging.getLogger(__name__)


def _number(low: int, high: int) -> Any:
    field = NumberSelectorConfig(min=low, max=high, step=1, mode=NumberSelectorMode.BOX)
    return vol.All(NumberSelector(field), vol.Coerce(int))


# Option, value when missing, field; in the order of the dialog.
OPTIONS: tuple[tuple[str, Any, Any], ...] = (
    (OPT_AUTO_FEATURES, False, BooleanSelector()),
    (OPT_DISCOVERY_MODE, False, BooleanSelector()),
    (OPT_CAP_AIR_QUALITY, 0, _number(0, 999)),
    (OPT_FAN_AUTO_VALUE, 0, _number(0, 999)),
    (OPT_CAP_LIGHT_COLOR, 0, _number(0, 999)),
    (OPT_CAP_AMBIENT_BRIGHTNESS, 0, _number(0, 999)),
    (OPT_CAP_AMBIENT_COLOR, 0, _number(0, 999)),
    (OPT_CAP_TIMER, 0, _number(0, 999)),
    (OPT_CAP_SPEED_TIMER, 0, _number(0, 999)),
    (OPT_SPEED_TEXT_SENSOR, False, BooleanSelector()),
    (OPT_AGGRESSIVE_KEEPALIVE, False, BooleanSelector()),
    (OPT_MQTT_HOST, DEFAULT_MQTT_HOST, TextSelector()),
    (OPT_MQTT_PORT, DEFAULT_MQTT_PORT, _number(1, 65535)),
    (OPT_CHECK_RELEASES, True, BooleanSelector()),
)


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
        except ElicaConnectionError:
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
        return await self._change_account("reauth_confirm", self._get_reauth_entry(), user_input)

    async def async_step_reconfigure(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Change the account of a hood when the user wants."""
        return await self._change_account("reconfigure", self._get_reconfigure_entry(), user_input)

    async def _change_account(
        self, step_id: str, entry: ElicaConfigEntry, user_input: dict[str, Any] | None
    ) -> ConfigFlowResult:
        """Accept an account only if it owns the hood of the entry."""
        errors = {}
        if user_input is not None:
            error = await self._read_account(user_input)
            if error is None and entry.data[CONF_DEVICE_ID] not in self._hoods:
                error = "other_account"
            if error is None:
                return self.async_update_reload_and_abort(entry, data_updates=user_input)
            errors["base"] = error
        return self.async_show_form(
            step_id=step_id,
            data_schema=_account_form(entry.data[CONF_EMAIL]),
            errors=errors,
        )


class ElicaOptionsFlow(OptionsFlowWithReload):
    """Functions of the hood and connection."""

    async def async_step_init(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        """Show every option in one form."""
        if user_input is not None:
            return self.async_create_entry(data=user_input)
        current = self.config_entry.options
        schema = {
            vol.Optional(option, default=current.get(option, missing)): field
            for option, missing, field in OPTIONS
        }
        return self.async_show_form(step_id="init", data_schema=vol.Schema(schema))

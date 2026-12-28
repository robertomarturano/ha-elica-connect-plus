# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Notice of a new release of the integration, for those who copied the files by hand."""

from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from .const import GITHUB_REPOSITORY, OPT_CHECK_RELEASES
from .coordinator import ElicaConfigEntry
from .localization import localized_key
from .release_check import async_setup_release_check

PARALLEL_UPDATES = 0


async def async_setup_entry(
    hass: HomeAssistant, entry: ElicaConfigEntry, async_add_entities: AddConfigEntryEntitiesCallback
) -> None:
    """Add the notice, unless it is off or the Marketplace tells already."""
    await async_setup_release_check(
        hass,
        entry,
        async_add_entities,
        GITHUB_REPOSITORY,
        enabled=entry.options.get(OPT_CHECK_RELEASES, True),
        translation_key=localized_key("release_check", entry.options),
    )

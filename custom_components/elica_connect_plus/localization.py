# Required Notice: Copyright © 2026 Roberto Marturano, robertomarturano.it
# Free for noncommercial use under the PolyForm Noncommercial License 1.0.0: see LICENSE.
# Commercial use requires the written permission of the author.
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Language of the integration, chosen for each hood; identities never depend on it."""

from collections.abc import Mapping
from typing import Any

from .const import OPT_LANGUAGE

LANGUAGES = ("en", "it", "de", "es", "fr", "nl", "pt")
AUTOMATIC = "auto"


def language_choice(options: Mapping[str, Any]) -> str:
    """Language in the options, or automatic: the one of Home Assistant."""
    choice = options.get(OPT_LANGUAGE)
    return choice if choice in LANGUAGES else AUTOMATIC


def localized_key(key: str, options: Mapping[str, Any]) -> str:
    """Key of a text in the chosen language.

    Home Assistant always reads the texts in its own language. Every file of the translations
    therefore also holds the texts of the other languages, under keys that end with _lang_ and
    the language: they are generated, never written by hand.
    """
    choice = language_choice(options)
    return key if choice == AUTOMATIC else f"{key}_lang_{choice}"

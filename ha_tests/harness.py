"""Home Assistant's test helpers, from the package that matches its version.

Home Assistant publishes them as pytest-homeassistant from 2026.11. For older
versions, such as the minimum in hacs.json, the community package
pytest-homeassistant-custom-component has the same helpers.
"""

from importlib.util import find_spec

if find_spec("pytest_homeassistant"):
    from pytest_homeassistant.common import MockConfigEntry, async_fire_time_changed
else:
    from pytest_homeassistant_custom_component.common import (
        MockConfigEntry,
        async_fire_time_changed,
    )

__all__ = [
    "MockConfigEntry",
    "async_fire_time_changed",
]

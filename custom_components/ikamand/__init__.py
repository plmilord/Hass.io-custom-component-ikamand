"""iKamand integration."""
import homeassistant.helpers.config_validation as cv
import voluptuous as vol

from .const import _LOGGER, API, COORDINATOR, DOMAIN, IKAMAND_COMPONENTS
from .coordinator import IkamandCoordinator
from .ikamand import Ikamand
from homeassistant.config_entries import SOURCE_IMPORT
from homeassistant.const import CONF_HOST
from homeassistant.exceptions import ConfigEntryNotReady
from homeassistant.helpers.device_registry import format_mac

CONFIG_SCHEMA = vol.Schema(
    {
        DOMAIN: vol.Schema(
            {
                vol.Required(CONF_HOST): cv.string,
            }
        )
    },
    extra=vol.ALLOW_EXTRA,
)


async def async_setup(hass, base_config):
    """Configure the iKamand component using flow only."""

    hass.data.setdefault(DOMAIN, {})

    if DOMAIN in base_config:
        # CONFIG_SCHEMA defines a single device (a dict), not a list
        hass.async_create_task(
            hass.config_entries.flow.async_init(
                DOMAIN, context={"source": SOURCE_IMPORT}, data=dict(base_config[DOMAIN])
            )
        )
    return True


def _migrate_entry_identity(hass, config_entry, ikamand):
    """Give entries created before v2.5 a title and a unique ID (the device MAC)."""
    updates = {}

    if not config_entry.title:
        updates["title"] = ikamand.device_name

    if config_entry.unique_id is None:
        unique_id = format_mac(ikamand.mac_address)
        if not any(
            entry.unique_id == unique_id
            for entry in hass.config_entries.async_entries(DOMAIN)
            if entry.entry_id != config_entry.entry_id
        ):
            updates["unique_id"] = unique_id

    if updates:
        hass.config_entries.async_update_entry(config_entry, **updates)


async def async_setup_entry(hass, config_entry):
    """Set up iKamand from a config entry."""

    ikamand = Ikamand(config_entry.data[CONF_HOST])

    await ikamand.get_info()

    if not ikamand._online:
        raise ConfigEntryNotReady

    _migrate_entry_identity(hass, config_entry, ikamand)

    coordinator = IkamandCoordinator(hass, config_entry, ikamand)
    await coordinator.async_config_entry_first_refresh()

    hass.data[DOMAIN][config_entry.entry_id] = {API: ikamand, COORDINATOR: coordinator}

    await hass.config_entries.async_forward_entry_setups(config_entry, IKAMAND_COMPONENTS)

    return True


async def async_unload_entry(hass, config_entry) -> bool:
    """Unload a config entry."""

    if unload_ok := await hass.config_entries.async_unload_platforms(config_entry, IKAMAND_COMPONENTS):
        hass.data[DOMAIN].pop(config_entry.entry_id)
    return unload_ok

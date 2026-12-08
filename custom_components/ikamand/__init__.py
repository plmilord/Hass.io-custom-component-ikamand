"""iKamand integration."""
import asyncio
import homeassistant.helpers.config_validation as cv
import voluptuous as vol

# Import the device class from the component that you want to support
from .const import _LOGGER, API, DOMAIN, IKAMAND_COMPONENTS
from .ikamand import Ikamand
from homeassistant.config_entries import SOURCE_IMPORT
from homeassistant.const import CONF_HOST
from homeassistant.exceptions import ConfigEntryNotReady
from homeassistant.helpers.device_registry import format_mac
from homeassistant.helpers.entity import Entity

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
    hass.data[DOMAIN][config_entry.entry_id] = {API: ikamand}

    await ikamand.get_info()

    if not ikamand._online:
        raise ConfigEntryNotReady

    _migrate_entry_identity(hass, config_entry, ikamand)

    # Tied to the config entry: cancelled automatically on unload/reload
    config_entry.async_create_background_task(hass, ikamand.get_data(), f"{DOMAIN}_get_data")

    await hass.config_entries.async_forward_entry_setups(config_entry, IKAMAND_COMPONENTS)

    return True


async def async_unload_entry(hass, config_entry) -> bool:
    """Unload a config entry."""

    if unload_ok := await hass.config_entries.async_unload_platforms(config_entry, IKAMAND_COMPONENTS):
        hass.data[DOMAIN].pop(config_entry.entry_id)
    return unload_ok


class iKamandDevice(Entity):
    """Representation of a iKamand device."""

    def __init__(self, ikamand, config_entry):
        """Initialize the iKamand device."""
        self._ikamand = ikamand
        self._unique_id = "iKamand"

    @property
    def should_poll(self) -> bool:
        """Home Assistant will poll an entity when the should_poll property returns True."""
        return True

    @property
    def unique_id(self):
        """Return a unique ID."""
        return self._unique_id

    @property
    def device_info(self):
        """Return the device information for this entity."""
        return {
            "identifiers": {(DOMAIN, self._ikamand.mac_address)},
            "manufacturer": "Kamado Joe",
            "name": self._ikamand.device_name,
            "sw_version": self._ikamand.firmware_version,
        }

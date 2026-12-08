"""iKamand switches."""
from .const import COORDINATOR, DOMAIN
from .entity import iKamandDevice
from homeassistant.components.switch import SwitchEntity
from homeassistant.const import UnitOfTemperature


async def async_setup_entry(hass, config_entry, async_add_entities):
    """Setup the iKamand switches."""

    coordinator = hass.data[DOMAIN][config_entry.entry_id][COORDINATOR]

    async_add_entities([FireItUp(coordinator, config_entry)])


class FireItUp(iKamandDevice, SwitchEntity):
    """Representation of Start iKamand switch."""

    _attr_translation_key = "fire_it_up"

    @property
    def unique_id(self) -> str:
        """Return a unique ID."""
        return f"{self._ikamand.mac_address}#fireitup"

    @property
    def icon(self):
        """Return the icon of the device."""
        return "mdi:fire"

    @property
    def extra_state_attributes(self):
        """Return the recommended times, in the Home Assistant unit system."""
        attrs = {"Recommended Times": ""}
        if self.hass.config.units.temperature_unit == UnitOfTemperature.FAHRENHEIT:
            attrs["200-400°F"] = "10 min"
            attrs["400-600°F"] = "20 min"
            attrs["600+°F"] = "30 min"
        else:
            # Same ranges as in °F, converted and rounded
            attrs["93-204°C"] = "10 min"
            attrs["204-316°C"] = "20 min"
            attrs["316+°C"] = "30 min"
        return attrs

    @property
    def is_on(self):
        """Get whether the switch is in on state."""
        return self._ikamand.starting

    async def async_turn_on(self, **kwargs):
        """Send the on command."""
        await self._ikamand.fire_it_up()
        await self.async_refresh_after_command()

    async def async_turn_off(self, **kwargs):
        """Send the off command."""
        await self._ikamand.shut_it_down()
        await self.async_refresh_after_command()

"""iKamand thermostats."""
from .const import _LOGGER, COORDINATOR, DOMAIN
from .entity import iKamandDevice
from homeassistant.components.climate import ClimateEntity, ClimateEntityFeature, HVACMode
from homeassistant.const import ATTR_TEMPERATURE, PRECISION_WHOLE, UnitOfTemperature

SUPPORT_HVAC = [HVACMode.HEAT, HVACMode.OFF]


async def async_setup_entry(hass, config_entry, async_add_entities):
    """Set up the iKamand thermostats."""

    coordinator = hass.data[DOMAIN][config_entry.entry_id][COORDINATOR]

    async_add_entities([IkamandThermostat(coordinator, config_entry)])


class IkamandThermostat(iKamandDevice, ClimateEntity):
    """Represents a iKamand thermostat."""
    _enable_turn_on_off_backwards_compatibility = False
    # The thermostat is the main feature of the device: it takes the device name
    _attr_name = None

    @property
    def icon(self):
        """Return the icon for this sensor."""
        return "mdi:grill"

    @property
    def supported_features(self):
        """Return the list of supported features."""
        return ClimateEntityFeature.TARGET_TEMPERATURE

    @property
    def unique_id(self):
        """Return the unique ID for this sensor."""
        return f"{self._ikamand.mac_address}#ikamand"

    @property
    def native_temperature_unit(self):
        """The iKamand works in °C; Home Assistant converts for display."""
        return UnitOfTemperature.CELSIUS

    @property
    def precision(self):
        """The iKamand reports whole degrees."""
        return PRECISION_WHOLE

    @property
    def native_current_temperature(self):
        """Return the current pit temperature (°C)."""
        return self._ikamand.pit_temp

    @property
    def native_target_temperature(self):
        """Return the target pit temperature (°C)."""
        return self._ikamand.target_pit_temp

    @property
    def target_temperature_step(self):
        """Return the supported step of target temperature."""
        return 1

    @property
    def hvac_mode(self):
        """Return current operation ie. heat, cool, idle."""
        return HVACMode.HEAT if self._ikamand.cooking else HVACMode.OFF

    @property
    def hvac_modes(self):
        """Return the supported operations."""
        return SUPPORT_HVAC

    async def async_set_hvac_mode(self, hvac_mode):
        """Set the operation mode."""
        if hvac_mode == HVACMode.HEAT:
            await self._ikamand.start_ikamand(self._ikamand.target_pit_temp)
        elif hvac_mode == HVACMode.OFF:
            await self._ikamand.stop_ikamand()
        else:
            _LOGGER.error("Invalid operation mode provided %s", hvac_mode)
            return
        await self.async_refresh_after_command()

    async def async_set_temperature(self, **kwargs):
        """Set new target temperature (Home Assistant already converted it to °C)."""
        temperature = kwargs.get(ATTR_TEMPERATURE)
        await self._ikamand.start_ikamand(round(temperature))
        await self.async_refresh_after_command()

    @property
    def min_temp(self):
        """The iKamand can control between 150°F-500°F (66°C-260°C)."""
        return 66

    @property
    def max_temp(self):
        """The iKamand can control between 150°F-500°F (66°C-260°C)."""
        return 260

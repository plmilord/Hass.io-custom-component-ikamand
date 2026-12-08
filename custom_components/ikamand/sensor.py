"""iKamand sensors."""
from .const import COORDINATOR, DOMAIN
from .entity import iKamandDevice
from homeassistant.components.sensor import SensorDeviceClass, SensorEntity, SensorStateClass
from homeassistant.const import PERCENTAGE, UnitOfTemperature


async def async_setup_entry(hass, config_entry, async_add_entities):
    """Set up the iKamand sensors."""

    coordinator = hass.data[DOMAIN][config_entry.entry_id][COORDINATOR]
    entities = [iKamandFanSensor(coordinator, config_entry)]

    for i in range(0, 3):
        entities.append(iKamandProbeSensor(i + 1, coordinator, config_entry))

    async_add_entities(entities)


class iKamandFanSensor(iKamandDevice, SensorEntity):
    """Represents a iKamand sensor."""

    _attr_translation_key = "fan"

    @property
    def icon(self):
        """Return the icon for this sensor."""
        return "mdi:fan"

    @property
    def native_value(self):
        """Return the fan speed (%)."""
        return self._ikamand.fan_speed

    @property
    def unique_id(self):
        """Return the unique ID for this sensor."""
        return f"{self._ikamand.mac_address}#Fan"

    @property
    def native_unit_of_measurement(self):
        """Return the unit of measurement the value is expressed in."""
        return PERCENTAGE

    @property
    def state_class(self):
        """Enable long-term statistics."""
        return SensorStateClass.MEASUREMENT


class iKamandProbeSensor(iKamandDevice, SensorEntity):
    """Represents a iKamand sensor."""

    _attr_translation_key = "probe"

    def __init__(self, item, coordinator, config_entry):
        """Initialize the device."""
        super().__init__(coordinator, config_entry)
        self._name = item
        self._attr_translation_placeholders = {"probe": str(item)}

    @property
    def icon(self):
        """Return the icon for this sensor."""
        return "mdi:thermometer"

    @property
    def native_value(self):
        """Return the probe temperature (°C); HA converts it to the system unit."""
        return getattr(self._ikamand, f"probe_{self._name}")

    @property
    def unique_id(self):
        """Return the unique ID for this sensor."""
        return f"{self._ikamand.mac_address}#probe_{self._name}"

    @property
    def native_unit_of_measurement(self):
        """The iKamand reports °C."""
        return UnitOfTemperature.CELSIUS

    @property
    def device_class(self):
        """Temperature device class: enables automatic °F conversion."""
        return SensorDeviceClass.TEMPERATURE

    @property
    def state_class(self):
        """Enable long-term statistics."""
        return SensorStateClass.MEASUREMENT

    @property
    def suggested_display_precision(self):
        """Display whole degrees, as before."""
        return 0

    @property
    def available(self) -> bool:
        """Return True if the probe is plugged in and the iKamand is reachable."""
        if getattr(self._ikamand, f"probe_{self._name}") is None:
            return False
        return super().available

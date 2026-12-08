"""Base entity for iKamand."""
from .const import DOMAIN
from homeassistant.helpers.update_coordinator import CoordinatorEntity


class iKamandDevice(CoordinatorEntity):
    """Representation of a iKamand device.

    Entities are updated by the coordinator; names come from the translations
    (translation_key), prefixed with the device name.
    """

    _attr_has_entity_name = True

    def __init__(self, coordinator, config_entry):
        """Initialize the iKamand device."""
        super().__init__(coordinator)
        self._ikamand = coordinator.ikamand

    @property
    def device_info(self):
        """Return the device information for this entity."""
        return {
            "identifiers": {(DOMAIN, self._ikamand.mac_address)},
            "manufacturer": "Kamado Joe",
            "name": self._ikamand.device_name,
            "sw_version": self._ikamand.firmware_version,
        }

    @property
    def available(self) -> bool:
        """Return True if the iKamand is reachable."""
        return super().available and self._ikamand.online

    async def async_refresh_after_command(self):
        """Read the iKamand right away so a command shows up without waiting for the next poll."""
        await self.coordinator.async_request_refresh()

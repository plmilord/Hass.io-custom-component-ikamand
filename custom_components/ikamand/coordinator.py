"""Data update coordinator for iKamand."""
from datetime import timedelta

from .const import _LOGGER, DOMAIN, UPDATE_INTERVAL_SECONDS
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator


class IkamandCoordinator(DataUpdateCoordinator):
    """Poll the iKamand and notify its entities."""

    def __init__(self, hass, config_entry, ikamand):
        """Initialize the coordinator."""
        super().__init__(
            hass,
            _LOGGER,
            config_entry=config_entry,
            name=DOMAIN,
            update_interval=timedelta(seconds=UPDATE_INTERVAL_SECONDS),
        )
        self.ikamand = ikamand

    async def _async_update_data(self):
        """Read the iKamand.

        Being offline is not an error here: the iKamand often drops off the
        network (power loss, restart) and recovers on its own. Entities use
        ikamand.online for their availability instead of raising UpdateFailed,
        which would log an error each time.
        """
        await self.ikamand.poll()
        return self.ikamand.data

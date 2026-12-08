<span align="center">

<a href="https://github.com/plmilord/Hass.io-custom-component-ikamand"><img src="https://raw.githubusercontent.com/plmilord/Hass.io-custom-component-ikamand/master/brand/icon.png" width="150"></a>

[![hacs_badge](https://img.shields.io/badge/HACS-Default-orange.svg)](https://github.com/hacs/integration)
[![GitHub release](https://img.shields.io/github/release/plmilord/Hass.io-custom-component-ikamand.svg)](https://GitHub.com/plmilord/Hass.io-custom-component-ikamand/releases/)
[![HA integration usage](https://img.shields.io/badge/dynamic/json?color=41BDF5&logo=home-assistant&label=integration%20usage&suffix=%20installs&cacheSeconds=15600&url=https://analytics.home-assistant.io/custom_integrations.json&query=$.ikamand.total)](https://analytics.home-assistant.io/custom_integrations.json)

# Home Assistant custom component - iKamand

</span>

Since the event where Kamado Joe stopped supporting his iKamand service... I tried to find a solution to give a second life to this module and avoid the dump!

**iKamand** is based on similar projects and the work of many people. During installation, all components are created in accordance with the iKamand!

## What you need

- Kamado Joe iKamand Smart Temperature Control and Monitoring Device

### How to connect the iKamand module to your WiFi router

<span align="center">

<img src="https://raw.githubusercontent.com/plmilord/Hass.io-custom-component-ikamand/master/images/connect.png" width="800"></a>

</span>

## Installation

You can install this integration via [HACS](#hacs) or [manually](#manual).

### HACS

Search for the iKamand integration and choose install. Reboot Home Assistant and configure the iKamand integration via the integrations page or press the blue button below.

[![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=ikamand)

### Manual

Copy the `custom_components/ikamand` to your custom_components folder. Reboot Home Assistant and configure the iKamand integration via the integrations page or press the blue button below.

[![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=ikamand)

## Configuration

The recommended way is the integrations page (see above). You can also configure the iKamand in `configuration.yaml`:

```yaml
ikamand:
  host: 192.168.1.50  # IP address or host name of your iKamand
```

Restart Home Assistant. Please note:

- The YAML entry is imported **once** as a regular integration entry; afterwards, the iKamand is managed from *Settings → Devices & services*. Later restarts do not create duplicates.
- Only **one** iKamand can be configured this way.
- The iKamand is identified by its MAC address: if its IP address changes, setting the new `host` (in YAML or through the integrations page) updates the existing entry instead of creating a second one. Giving your iKamand a fixed IP address (DHCP reservation) is still recommended.
- The iKamand must be powered on and reachable when Home Assistant starts, otherwise the import is retried only at the next restart.

### Temperature units

Temperatures follow the Home Assistant unit system (°C or °F). To show a probe sensor or a probe target in another unit, open the entity in Home Assistant, go to its settings and change its *Unit of measurement*. The thermostat (climate entity) always follows the Home Assistant unit system.

## Preview

<span align="center">

<img src="https://raw.githubusercontent.com/plmilord/Hass.io-custom-component-ikamand/master/images/preview_1.png" width="600"></a>

</span>

Entity names are shown with the device name in front (e.g. *iKamand-693E Fan*) and are translated in English, French, Norwegian and Portuguese.

Sensors | Type | Tested | Programmed entity attributes
------- | ---- | ------ | ----------------------------
Fan | Sensor | ✓ | N/A
Probe 1 | Sensor | ✓ | N/A
Probe 2 | Sensor | ✓ | N/A
Probe 3 | Sensor | ✓ | N/A

Controls | Type | Tested | Programmed entity attributes
-------- | ---- | ------ | ----------------------------
Fire It Up | Switch | ✓ | Recommended Times (in the Home Assistant unit)<br>200-400°F / 93-204°C...10 min<br>400-600°F / 204-316°C...20 min<br>600+°F / 316+°C.........30 min
*Device name* (e.g. iKamand-693E) | Climate | ✓ | N/A
Probe 1 Target T° | Number | ✓ | N/A
Probe 2 Target T° | Number | ✓ | N/A
Probe 3 Target T° | Number | ✓ | N/A
Set Fan Duration | Number | ✓ | N/A

## Task List

### Completed

- [x] Bring the ability to configure this custom component via the entries in configuration.yaml
- [x] Better error and exception handling to make this component transparent to the user
- [x] Integrate the main ```ikamand``` program to improve connectivity, better error handling and eliminate dependency
- [x] Make the sensors work properly
- [x] Support Celsius to Fahrenheit

## Inspiration / Credits

- https://github.com/slinkymanbyday/ikamand-ha | Forked project, initial inspiration!
- https://github.com/slinkymanbyday/ikamand | Main program in Python to interface the iKamand module.

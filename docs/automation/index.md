# Smart home

What runs in the house: Home Assistant, Apple Home as the everyday interface, the cameras and the weather station, plus radio receivers and a few optional projects. It all runs on the [infrastructure](../platform/index.md).

| Page | What it covers |
| --- | --- |
| [Home Assistant](home-assistant.md) | HA OS as a Proxmox VM, integrations, config in Git |
| [Apple Home and HomeKit Bridge](apple-home.md) | Apple Home stays the everyday interface; HA fills the gaps |
| [Cameras](../data/cameras.md) | eufy on a HomeBase, no subscription, pictures in the timeline and digest |
| [Weather station](../data/weather.md) | The Tempest, read locally, and the evening weather report |
| [Radio (ADS-B and APRS)](../extras/radio.md) | Spare Pis as aircraft and packet radio receivers |
| [Optional projects](../extras/optional.md) | Energy monitoring and other things to add later |

Everything here writes its history to InfluxDB; see [data and reports](../data/index.md) for what happens to it.

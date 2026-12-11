# Weather station

A **Tempest** station at each home. Its hub broadcasts on the LAN, and [Home Assistant](../automation/home-assistant.md)'s WeatherFlow integration reads it locally.

## The fake-rain problem

The Tempest's haptic rain sensor reports rain when wind shakes the mount. Two fixes:

1. **A cloud cross-check.** A small HA package polls the Tempest cloud API every 5 minutes with a personal access token (stored in `secrets.yaml`). "Raining" only turns on when the cloud agrees, and "rain today" uses the cloud's corrected total.
2. **A rigid mount,** and nowhere for birds to perch.

## The weather sheet

Every evening a **one-page PDF** of the last 24 hours is emailed and archived:

- Six stat tiles: high and low, humidity, station pressure and its 3-hour trend, peak gust, rain and lightning, UV and sun.
- Every time series stacked on one shared time axis: temperature with feels-like and dew point, humidity, pressure, hourly wind direction, wind, rain, lightning, solar, UV, with night shaded.
- A wind rose, and each measure against the 14 days before.
- Styled like the [Grafana](grafana.md) Weather dashboard. No AI: fixed queries and a fixed layout, in Python with matplotlib.
- The subject line carries the summary, e.g. "Weather · Mon · 62°/39°, 0.37 in, gust 31 mph".

An example, with sample data in the real layout: a cold front coming through mid-morning, with rain, lightning and a wind shift to the northwest.

![Example weather sheet](../assets/examples/weather-sheet.png){ loading=lazy }

## Tips

- Station pressure isn't sea-level pressure; label it.
- The hub is Wi-Fi only. If you move it (into a rack, say), watch its signal readings for a day.
- The station is solar-charged; its battery voltage belongs on the Power dashboard.

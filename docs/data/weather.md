# Weather station

A **Tempest** station at each home. Its hub broadcasts on the LAN, and [Home Assistant](../automation/home-assistant.md)'s WeatherFlow integration reads it locally.

## The fake-rain problem

The Tempest's haptic rain sensor reports rain when wind shakes the mount. Two fixes:

1. **A cloud cross-check.** A small HA package polls the Tempest cloud API every 5 minutes with a personal access token (stored in `secrets.yaml`). "Raining" only turns on when the cloud agrees, and "rain today" uses the cloud's corrected total.
2. **A rigid mount,** and nowhere for birds to perch.

## The weather report

Every evening a report of the last 24 hours goes out, in the same design as the [daily digest](digests.md#one-design-for-all-three): a short email with the numbers and a summary, and a full report on the website.

- Stat tiles: high and low, rain, peak gust, station pressure and its trend.
- A plain-English summary, including anything unusual against the last two weeks ("peak gust highest in two weeks").
- Interactive charts on one time axis: temperature with feels-like and dew point, humidity, wind with gust and lull, pressure, rain and lightning, sun and UV.
- A wind rose, and each measure against the 14 days before.
- No AI: fixed queries and a fixed layout. Archived by day like the digests, with a PDF printout.

An example, with made-up data: a cold front coming through mid-morning, with rain, lightning and a wind shift to the northwest.

=== "Full report"

    ![Example weather report on the website](../assets/examples/report-weather.png){ loading=lazy }

=== "Emails"

    The short emails for the daily digest, weekly digest and weather report.

    ![Example report emails](../assets/examples/emails.png){ loading=lazy }

## Tips

- Station pressure isn't sea-level pressure; label it.
- The hub is Wi-Fi only. If you move it (into a rack, say), watch its signal readings for a day.
- The station is solar-charged; its battery voltage belongs on the Power dashboard.

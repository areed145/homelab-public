# Sky Cam

![Sky Cam logo](../assets/sky-cam/logo.svg){ .hero-logo width="160" }

A pan-tilt camera on the shed at the [main home](../houses/main-house.md) that photographs storms as they come in and low planes as they pass, and watches the garden the rest of the time. A small tracker works out where to look and tells [Home Assistant](../automation/home-assistant.md), which aims the camera and takes the pictures. Storms become time-lapses in the evening weather report, and every plane pass is checked so the tracker learns what the camera can really see.

!!! note "Status (Dec 2026)"
    The camera is on the shed and in Home Assistant, and the tracker is running. The plane filter is being tuned from the review answers. The dashboards below show sample data.

## How it fits together

```mermaid
flowchart LR
  R[NWS radar storm cells] --> T
  A[ADS-B feeds] --> T
  M[METAR cloud ceiling] --> T
  T[Sky tracker<br/>small LXC on Proxmox] -- webhook: storm, plane, moon --> HA[Home Assistant]
  HA -- aim preset, take stills --> C[Reolink TrackMix<br/>wide + zoom lens]
  C --> N[NAS: stills and time-lapses]
  HA --> I[InfluxDB] --> G[Grafana: Sky Cam dashboards]
  N --> D[Weather report and digest]
```

- **The camera:** a Reolink TrackMix WiFi, a 4K fixed wide lens plus a 6x zoom lens that pans 355° and tilts 90°, on a corner bracket tight under the shed's eave. Home Assistant's built-in Reolink integration drives it.
- **The tracker:** one Python service, standard library only, in a small LXC on the house's Proxmox host. It tracks storms and planes, publishes the moon's position for calibration, and serves a live status page.
- **Home Assistant:** turns storm mode on and off, picks the preset nearest the target's bearing, and takes the pictures.

## Storms

[![The Sky Cam storms dashboard: each storm-mode session as a time-lapse, with the radar report under each frame](../assets/sky-cam/storms.jpg)](../assets/sky-cam/storms.jpg)

Every 2 minutes the tracker fetches the NWS storm attribute feed (from the Iowa Environmental Mesonet) and follows each cell across scans with the radar cell tracking from [Coconut Barometer](https://areed145.github.io/coconut-barometer/radar/). A cell of 50 dBZ or more, moving steadily, whose path comes within 10 km in the next hour turns **storm mode** on.

| Situation | A picture every |
|---|---|
| Storm more than 30 minutes away | 60 s |
| Storm within 30 minutes, or raining | 20 s |
| Lightning within 10 km (from the [Tempest](weather.md)) | 10 s |
| Night | 60 s, only while lightning is within 25 km |

At 8 PM each storm becomes an MP4 time-lapse, and the weather report shows four stills (arrival, the strongest radar moment, peak lightning and clearing). Grafana's **Sky Cam storms** dashboard plays each session with the nearest radar report under every frame, and charts each cell's distance, ETA and reflectivity beside the lightning.

## Planes

[![What the Sky Cam is watching: the camera's view, the blocked arc, the tracker's aim, and planes colored by altitude](../assets/sky-cam/map.jpg)](../assets/sky-cam/map.jpg)

Every 5 seconds the tracker reads free ADS-B feeds within 15 nautical miles and projects each plane ahead. It sends the camera only to a plane that will, in the next 90 seconds, be above the rooftops in that direction, inside the frame, and big enough in the picture to see (wingspan over slant range, at least a few pixels). A plane above the cloud ceiling (from the nearest airport's METAR) counts as clouded out.

[![Plane passes: each pass's burst of zoom pictures with what ADS-B predicted and the review answer](../assets/sky-cam/planes.jpg)](../assets/sky-cam/planes.jpg)

Each pass is a burst of 15 zoom pictures. Grafana's **Sky Cam planes** dashboard shows every burst with the plane's type, bearing, elevation, distance and predicted size, and the answer from review.

## Review and calibration

A pass is a prediction, so each one is checked two ways:

- **By a person:** the status page's review queue shows the pictures with a ring where the plane should be. Answer Plane seen or No plane, and click the plane to record how far off the ring was.
- **By Claude:** every hour, the digest container finds the frame with the biggest small change in the sky and asks Claude whether an aircraft is visible, given what ADS-B predicted.

The tracker keeps a **sky model**: the rooftop line around the camera, each preset's real bearing, the middle of the frame and the smallest visible plane. A nightly refit proposes changes from the review answers, and a weekly sweep traces the skyline from fresh zoom stills to catch a bumped camera. Nothing changes until it's approved on the status page, and every approval can be rolled back. A 3D view draws the spotting volume, the rooftops and every reviewed pass.

## Mounting

[![The camera on the shed's corner bracket, with plan and side views of what it can see](../assets/sky-cam/mounting.jpg)](../assets/sky-cam/mounting.jpg)

- **Upright, under the eave:** Reolink says to mount the TrackMix upright only, and the eave keeps the rain off. No hood, because a hood cuts off the sky when the camera aims level.
- **How high it sees:** the zoom lens tilts to about level, and at 1x its frame reaches about 25° above the horizon. That's enough for an incoming shelf cloud and storm towers, but not straight overhead.
- **Finding north:** the camera doesn't know which way it faces. Calibrate the pan sensor against two or three landmarks on a satellite map, or against the moon, whose azimuth the tracker publishes.
- **Night:** infrared off. City sky glow lights the clouds enough for lightning, and rain reflects the infrared.

## The garden between storms

The stock-tank beds sit below the camera, so it watches them when no storm is near: one picture a day at 5 PM for a monthly growth time-lapse, a few lines from Claude in the weekly digest on what's flowering, and a push when an animal is in the beds at night.

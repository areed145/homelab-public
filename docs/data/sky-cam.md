# Sky Cam

![Sky Cam logo](../assets/sky-cam/logo.svg){ .hero-logo width="160" }

A pan-tilt camera on the shed at the [main home](../houses/main-house.md) that photographs storms as they come in and low planes as they pass, and watches the garden the rest of the time. A small tracker decides where to look, moves the camera itself, takes the pictures, and checks each plane pass so it learns what the camera can really see. Storms become time-lapses in the evening weather report.

!!! note "Status (Dec 2026)"
    The camera is on the shed and the tracker drives it end to end: storms, plane passes, the garden picture, sunsets and the night sky. Home Assistant only supplies the weather station's lightning and rain and sends the alerts. The camera is calibrated against a lidar skyline, and passes steer the zoom lens straight to each plane. The dashboard pictures below show sample data.

Every step as a flowchart: [Sky Cam: how it works](sky-cam-flows.md).

## How it fits together

```mermaid
flowchart LR
  R[NWS radar storm cells] --> T
  A[Its own ADS-B receiver<br/>internet feeds as the fallback] --> T
  M[METAR cloud ceiling] --> T
  O[Satellite orbits] --> T
  L[USGS lidar skyline] --> T
  HA[Home Assistant] -- lightning, rain --> T
  T[Sky tracker<br/>Raspberry Pi 5 in the shed] -- heartbeat, health --> HA
  T -- pan, tilt, zoom, stills --> C[Reolink TrackMix<br/>wide + zoom lens]
  T <-- crops and stills, verdicts --> CL[Claude]
  T --> N[NAS: stills and bursts]
  T --> I[InfluxDB] --> G[Grafana: Sky Cam dashboard]
  N --> D[Digest container:<br/>storm videos, reports] --> G
```

- **The camera:** a Reolink TrackMix WiFi, a 4K wide lens and a 6x zoom lens side by side on a head that pans 355° and tilts 90°, on a corner bracket tight under the shed's eave. It's wired since Dec 20, 2026.
- **The tracker:** one Python service on a Raspberry Pi 5 in the shed, next to the camera, since Dec 21, 2026. It ran in a small LXC on the house's Proxmox host before, and that copy is kept, switched off, as the way back. It reads the feeds, moves the camera through Reolink's HTTP API, writes InfluxDB and the NAS at the hub over Tailscale, and serves a status page with Live, Map, Review, Calibrate, 3D, Logs and Settings tabs. The page also opens from anywhere through a [Cloudflare Tunnel](../platform/public-access.md) behind Access. A merge to `main` deploys itself within 5 minutes and rolls back if the new release isn't healthy.
- **One camera, many jobs:** every job asks the tracker's camera driver for the camera, in one order: a calibration sweep that has started, a storm, a satellite pass, a plane pass, the garden picture, sunset pictures, other sweeps, then the meteor watch. A more important job takes the camera over at once.
- **Home Assistant:** supplies the [Tempest](weather.md)'s lightning and rain, and pushes the tracker's health alerts (and "tracker silent" when its heartbeat stops).

## Storms

[![The Sky Cam storms dashboard: each storm-mode session as a time-lapse, with the radar report under each frame](../assets/sky-cam/storms.jpg)](../assets/sky-cam/storms.jpg)

Every 2 minutes the tracker fetches the NWS storm attribute feed (from the Iowa Environmental Mesonet) and follows each cell across scans with the radar cell tracking from [Coconut Barometer](https://areed145.github.io/coconut-barometer/radar/). Storm mode is on while a cell of 50 dBZ or more, moving steadily, will come within 10 km in the next hour, or a cell is in the camera's view. The zoom lens turns to the preset nearest the storm, and both lenses take pictures:

| Situation | A picture every |
|---|---|
| Storm more than 30 minutes away | 60 s |
| Storm within 30 minutes, or raining | 20 s |
| Lightning within 10 km (from the [Tempest](weather.md)) | 10 s |
| Night | 60 s, only while lightning is within 25 km |

Every hour the digest container turns each finished storm into videos, one for each lens, and the evening weather report shows four stills (arrival, the strongest radar moment, peak lightning and clearing). Two days after a storm, once its videos are made and complete, the hub's Proxmox host deletes the stills they hold. Grafana's **Sky Cam** dashboard plays each storm's video with the nearest radar report under every frame, and charts each cell's distance, ETA and reflectivity beside the lightning.

## Planes

[![What the Sky Cam is watching: the camera's view, the blocked arc, the tracker's aim, and planes colored by altitude](../assets/sky-cam/map.jpg)](../assets/sky-cam/map.jpg)

Every second the tracker reads the planes within 15 nautical miles from its own ADS-B receiver, an ADSBexchange Blue stick like the [weekend home's](../extras/radio.md) (or every 5 seconds from free internet feeds, when its own is silent) and projects each plane ahead. A plane counts as a pass when, in the next 90 seconds, it will be above the rooftops in that direction, inside the frame, away from the sun, and big enough in the picture to see (wingspan over slant range; at night any plane, since it shows as its lights). A plane above the cloud ceiling (from the nearest airport's METAR) counts as clouded out.

For each pass the tracker picks one moment: where the plane will be biggest in the picture, with room over the rooftops. Once the camera is calibrated, the zoom lens steers straight to that spot, zooms as far as it can while the plane is still sure to be in the frame, and takes a burst there with a short shutter. Before that, it uses the nearest preset.

While it waits, every new position goes to the pass. If the plane turns, the aim, the zoom and the moment move with it, and the camera gives up only after four looks in a row with nowhere left to see it. The wide lens watches the plane too, and corrects the aim if ADS-B is late. It turns with the zoom lens, so it's trusted only once calibration has placed it on the head. Each burst is also stacked into one sharper picture of the plane.

[![Plane passes: each pass's burst of zoom pictures with what ADS-B predicted and the review answer](../assets/sky-cam/planes.jpg)](../assets/sky-cam/planes.jpg)

The same Grafana dashboard shows every burst with the plane's type, bearing, elevation, distance and predicted size, Claude's verdict and the review answer.

## Review

A pass is a prediction, so each one is checked:

- **By Claude:** right after the pass, Claude looks at two crops around where the plane should be and says whether it's there, or whether roofs, clouds, a bird or empty sky explain it. The verdict goes onto the pass's record and its review card. It never tunes anything.
- **By a person:** the status page's Review tab shows each pass's pictures with a ring where the plane should be, the stacked picture and Claude's verdict. Answer Plane seen or No plane, and click the plane to record how far off the ring was; a mark that doesn't move along the plane's track is taken for a bird. The tracker also looks for a speck that sits at the same offset in most of the pictures and offers it as the mark. It learns from its own find only when Claude saw a plane too, or when Claude didn't say and the plane was under the clouds by day.

The answers feed two loops. Each found plane trims the next pass's aim and tells auto zoom how much error to allow; a miss of more than 15° is ignored, since that's a turn or another plane. And every night a refit proposes new filter values (the smallest visible plane, the farthest distance, the margin over the rooftops) from what was seen and what wasn't. Nothing changes until it's approved on the status page, and every approval can be rolled back.

## Calibration

[![The 3D calibration view in Orbit: the lidar yard colored by ground, buildings and trees, with a still in front of the lens and the tie points' rays](../assets/sky-cam/calibrate3d-orbit.jpg)](../assets/sky-cam/calibrate3d-orbit.jpg)

The camera's pan and tilt sensors don't say where it points in the sky, so the tracker fits a camera model: the lens's width and distortion at each zoom, and the mount's pointing terms as a telescope uses them. It's anchored to something independent of the camera: the true skyline of rooftops and trees around the shed, from the USGS 3DEP lidar point cloud.

- **Observations:** a Calibrate run (the button, a clear morning until each preset has enough stills, then weekly) visits every preset at two tilts with both lenses, then steps the zoom from 1x to 6x. Matching each zoom step onto the one before measures every step's width, middle and distortion. Each still's skyline is traced and fitted against the lidar; stills from several runs are combined so clouds drop out, and Claude checks each trace. Stars, planets, the Sun and the Moon add points with exactly known places, and tie points can be placed by hand in a 3D view of the lidar and the stills. Matches between neighboring stills where they overlap tie the presets to each other.
- **The fit:** one robust least-squares fit over all of it and both lenses (the wide lens as an offset on the same head), with held-out checks. A fit that passes the checks becomes a proposed camera version, shown with each still's overlay against the camera in use.
- **The 3D view:** the lidar scene drawn through the calibrated camera. From the lens, the lidar points, roof edges and the traced skyline sit on top of a kept still, so a wrong fit shows at a glance; in Orbit (above), the yard is seen from outside with each still's view and the tie points' rays. Tie points and stretches where the lidar is out of date are marked there.
- **Approve:** approving a version makes it the one camera everything uses: steering, the review rings, plane sizes, the overlays and the pass filter. The rooftop line is the lidar skyline seen from the approved lens position. Any earlier version can be rolled back to.

[![The Airspace view, where the Sky Cam can spot a light plane: the airspace where a Cessna-size plane shows big enough, with the 500 and 1,000 ft rings and the reviewed passes as dots](../assets/sky-cam/airspace.jpg)](../assets/sky-cam/airspace.jpg)

The same 3D page's **Airspace** view draws the spotting volume through the approved camera: the airspace where a light plane shows big enough with the most zoom that still holds it, above the rooftops in use, with every reviewed pass as a dot (green seen, red missed in clear sky, gray above the clouds).

## Mounting

[![The camera on the shed's corner bracket, with plan and side views of what it can see](../assets/sky-cam/mounting.jpg)](../assets/sky-cam/mounting.jpg)

- **Upright, under the eave:** Reolink says to mount the TrackMix upright only, and the eave keeps the rain off. No hood, because a hood cuts off the sky when the camera aims level.
- **How high it sees:** the zoom lens tilts to about level, and at 1x its frame reaches about 25° above the horizon. That's enough for an incoming shelf cloud and storm towers, but not straight overhead. A wedge that tips the camera back about 25° is planned, so the zoom lens can look higher; the tracker already aims and levels the pictures through it.
- **Night:** infrared off. City sky glow lights the clouds enough for lightning, and rain reflects the infrared.

## The night sky

After dark the tracker works out which bright satellites (the space stations and about 150 others) cross the camera's sky in sunlight, and shoots each pass with a trail picture. On clear nights an optional meteor watch rests on one preset and looks for streaks between other jobs.

## The garden between storms

The stock-tank beds sit below the camera, so it watches them when no storm is near: one picture a day timed to the sun so the light stays the same through the year, sunset stills for the weekly highlights, a few lines from Claude in the weekly digest on what's flowering, and a push when an animal is in the beds at night.

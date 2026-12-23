# Sky Cam: how it works

The [Sky Cam](sky-cam.md) tracker as a set of flowcharts: what runs, when, and what decides each step. Click a chart to zoom it with the scroll wheel, or use its fullscreen button.

## The parts and what flows between them

One service, the tracker on a Raspberry Pi 5 in the shed, does everything. It reads the Pi's own ADS-B receiver and the outside feeds, decides what's worth a picture, moves the camera itself through the Reolink HTTP API, and writes what it saw to InfluxDB and the hub's NAS. Home Assistant only supplies the Tempest's lightning and rain, and pushes alerts to the phone.

```mermaid
flowchart TB
  subgraph feeds["Outside feeds"]
    adsb["ADS-B, when the Pi's own is silent<br/>adsb.lol, adsb.fi, airplanes.live"]
    radar["NWS storm cells<br/>Iowa Mesonet"]
    metar["Nearest airport METAR<br/>cloud ceiling"]
    celes["CelesTrak orbits"]
    usgs["USGS 3DEP lidar<br/>built once"]
  end
  subgraph main["Main home's LAN"]
    ha["Home Assistant<br/>Tempest lightning and rain;<br/>watchdog and tracker-silent alerts"]
    cam["Reolink TrackMix<br/>zoom lens and wide lens"]
    subgraph pi["Raspberry Pi 5 in the shed"]
      readsb["ADS-B receiver<br/>readsb, tar1090"]
      tracker["The tracker<br/>app.py and its parts"]
      page["Status page :8080<br/>Live, Map, Review,<br/>Calibrate, 3D, Logs, Settings"]
      state[("Tracker state<br/>sky model, camera versions,<br/>review.db with each verdict,<br/>observations.db")]
    end
    tunnel["Small LXC on Proxmox<br/>Cloudflare Tunnel for the page"]
  end
  subgraph hub["The hub, over Tailscale"]
    influx[("InfluxDB")]
    nas[("NAS<br/>stills, bursts, garden")]
    digest["Digest container<br/>storm videos, reports"]
    grafana["Grafana<br/>Sky Cam page"]
  end
  claude["Claude API"]

  readsb -- "planes, every 1 s" --> tracker
  adsb -. "fallback, every 5 s" .-> tracker
  radar --> tracker
  metar --> tracker
  celes --> tracker
  usgs -. "built once" .-> state
  ha -- "lightning, rain (REST)" --> tracker
  tracker -- "moon heartbeat, health (webhook)" --> ha
  tracker <-- "PtzCtrl, GetPtzCurPos, Snap" --> cam
  tracker -- "each pass's two crops;<br/>each kept calibration still" --> claude
  claude -- "verdict: seen, roofs, clouds, bird or empty;<br/>where the rooftops are in a still" --> tracker
  tracker <--> state
  tracker --> page
  tunnel -- "from anywhere,<br/>behind Access" --> page
  tracker -- "passes with Claude's verdict<br/>and your answer, storms,<br/>live map, timings" --> influx
  tracker -- "pictures (SMB)" --> nas
  influx --> grafana
  nas --> digest
  digest -- "storm videos" --> grafana
```

Claude does two jobs for the tracker, and both answers come back into it. For each pass, Claude checks the two crops, and its verdict goes onto the pass's InfluxDB point and into the review card beside your answer. It never tunes anything; only your answers do. For calibration, Claude looks once at each kept still and traces where the rooftops are, and the fit drops the traced columns that disagree with that ([Calibration](#calibration)). Separately, the digest container asks Claude about each burst on the NAS for the reports.


## The core loop: what runs when

`app.py` makes each part once and starts the loops. The aircraft look (every second from the Pi's own receiver, every 5 seconds from an internet feed) runs in the main thread, so a slow radar or METAR answer never delays it. Every background loop is supervised by `loops.py`: a failed round is logged and the next one comes as usual, and each round leaves a heartbeat for the watchdog.

```mermaid
flowchart TB
  start(["The tracker service starts app.py"]) --> parts["Make the parts once:<br/>camera driver, passes, storms, garden,<br/>sunset, night sky, calibration, review queue"]
  parts --> page["Status page thread :8080"]
  parts --> bg["Start the background loops"]
  parts --> ready["Tell systemd READY"]
  ready --> main

  subgraph main["Main thread, every 1 s"]
    direction TB
    due{"Aircraft look due?<br/>1 s after the Pi's own feed answers,<br/>5 s after an internet one"} -- yes --> look["sky.aircraft:<br/>fetch ADS-B, find passes, offer each<br/>new one, and tell the pass being<br/>followed where its plane is now"]
    due -- no --> ping
    look --> ping{"Watchdog loop<br/>going round?"}
    ping -- yes --> wd["Ping systemd's watchdog"]
    ping -- no --> skip["Skip the ping:<br/>systemd restarts the tracker"]
  end

  subgraph loops["Background loops (loops.py)"]
    direction TB
    weather["Weather: storm cells every 2 min,<br/>METAR every 10 min, moon every 5 min"]
    calib["Calibration tick every 2 min:<br/>nightly refit, clear mornings, weekly<br/>Calibrate, sightings, star sweep"]
    garden["Garden picture"]
    sunset["Sunset pictures"]
    night["Night sky: satellites and meteors"]
    health["Watchdog every minute"]
    timing["Timings to InfluxDB every minute"]
  end
  bg --> loops
```

InfluxDB writes go through a thread of their own, and the work after a pass (crops, stack, Claude's check, the Review row) through another, so neither holds up the camera. When the service stops, the last pass's work, the queued writes and the databases are finished first.

`--once` runs one weather and aircraft round and prints it instead (the deploy's check).

## A plane pass, end to end

From an ADS-B report to a card in the Review tab. `sky.py` decides which planes are worth a picture, and `passes.py` follows them.

```mermaid
flowchart TB
  feed["Every 1 s (5 s from an internet feed):<br/>planes within 15 nm from the first<br/>feed that answers, the Pi's own first"] --> proj["Project each plane's track<br/>90 s ahead"]
  proj --> visible{"Shows in the camera's sky?<br/>on its way in, over the rooftops by AIM_MARGIN,<br/>under the top of the picture, off the shed,<br/>away from the sun, at least MIN_PX big<br/>(any size at night), at least 10 s out"}
  visible -- no --> drop1(["Not a pass"])
  visible -- yes --> moment["Pick the one moment worth shooting:<br/>steerable: biggest in the picture with<br/>AIM_ROOM over the rooftops, then widest gap;<br/>presets: widest gap over the rooftops"]
  moment --> twice{"Seen in the last look too?"}
  twice -- no --> wait1(["Wait for a second look"])
  twice -- yes --> offer["passes.offer"]
  offer --> point["Write sky_cam_aircraft to InfluxDB<br/>(every pass counts, followed or not)"]
  point --> whynot{"Follow it?<br/>no storm due or in view,<br/>night passes on if dark,<br/>not following a bigger plane"}
  whynot -- no --> skip(["Logged, not followed"])
  whynot -- yes --> claim{"camera.claim pass"}
  claim -- "busy: calibration, storm<br/>or satellite has it" --> skip
  claim -- lease --> trims["Aim feedback: trim the aim<br/>by the recent misses"]
  trims --> steer{"Can steer?<br/>Live steering on, tracker drives the camera,<br/>approved camera with a tilt scale,<br/>target outside the pan's dead zone"}
  steer -- yes --> direct["Steer straight to the moment's<br/>bearing and elevation, no preset first;<br/>zoom from the burst plan"]
  steer -- no --> preset["Go to the nearest compass preset<br/>(never S); auto zoom"]
  direct --> shutter["Short shutter by day"]
  preset --> shutter
  shutter --> how{"Steered?"}
  how -- yes --> hold["Hold there, and keep the aim right<br/>(next chart)"]
  hold --> burst["A burst around the moment,<br/>a picture every 0.5 s"]
  how -- no --> sched["A still every 2 s from 13 s before<br/>until it leaves; next preset once<br/>it's 30 degrees off"]
  hold -- "plane lost,<br/>4 looks in a row" --> home
  burst --> stop
  sched --> stop["Ends when the pictures are done, or early<br/>for a storm or a better plane"]
  stop --> home["Exposure back, zoom 1x, Garden;<br/>release the camera"]
  home --> finish["After-pass worker: stack the burst, Claude<br/>checks the two crops (when it took both),<br/>verdict onto the same point"]
  finish --> queue["Into the review queue,<br/>with whatever pictures it took"]
```

The four review pictures are frames 5, 7, 9 and 11. On a steered pass they're the burst's start, the moment, halfway out and the burst's end; on presets, 5 s before the moment, at it, 5 s after and 10 s after.

### When the plane turns

While the camera waits for the burst, each ADS-B look goes to the pass (`sky.keep_following`, `passes.track`), so the aim, the burst and the review ring go by the plane's latest position, and the plan changes in place without giving up the camera.

```mermaid
flowchart TB
  look["Each look: the plane's latest position"] --> shows{"Will it still show at<br/>the planned moment?"}
  shows -- yes --> better{"A better moment? It clears the rooftops<br/>by REAIM_GAIN (3 degrees) more than<br/>the plan's own moment does now"}
  better -- yes --> newplan["The plan moves to it:<br/>new moment, new zoom"]
  better -- no --> keep["The plan stands"]
  shows -- no --> out{"Any moment left, on the way in<br/>or on the way out?"}
  out -- yes --> newplan2["The plan moves to it<br/>(on the way out, a burst of<br/>at most 2.5 s each side)"]
  out -- no --> lost{"4 looks in a row<br/>(LOST_LOOKS)?"}
  lost -- yes --> drop(["Dropped: back to Garden"])
  lost -- no --> keep
  newplan --> aim
  newplan2 --> aim
  keep --> aim{"Move the lens again?<br/>the turn moved the aim 1 degree (RESTEER_MIN),<br/>the wide lens sees it 0.4 degrees off (REFINE_MIN),<br/>or the last move ran out of time"}
  aim -- yes --> steer["Steer to it"]
  aim -- no --> wait["Hold still"]
  steer --> lead{"1.5 s to the burst<br/>(REFINE_LEAD)?"}
  wait --> lead
  lead -- no --> look
  lead -- yes --> burst(["The plan is fixed: the burst"])
```

The wide lens turns with the zoom lens, so its stills count only when a fitted camera version places it on the head, and only stills from one pose are compared.

## Who gets the camera

Every job asks `camera.py` for the camera and gets a lease. One order, `camera.MODES`, decides; no job has its own rules about who goes first.

```mermaid
flowchart TB
  ask["A job calls camera.claim(job)"] --> free{"Camera free?"}
  free -- yes --> grant["Lease granted"]
  free -- no --> rank{"Job ranks above<br/>the holder?"}
  rank -- yes --> take["Take it over: the old lease is lost,<br/>its next move raises Busy and it stops"]
  take --> grant
  rank -- no --> better{"A pass replacing a pass?<br/>(the same plane re-aimed, or a<br/>plane 1.5 times as big)"}
  better -- yes --> take
  better -- no --> none["claim returns None:<br/>the job waits its turn or skips"]
  grant --> moves["Each move, zoom and exposure change<br/>holds the move lock, one at a time"]
  moves --> done["Job ends: it sends the camera back<br/>to Garden and releases the lease"]
```

```mermaid
flowchart TB
  c["1 Calibration (a sweep that has started)"] --> s["2 Storm"] --> sat["3 Satellite pass"] --> p["4 Plane pass"]
  p --> g["5 Garden picture"] --> sun["6 Sunset pictures"] --> sw["7 Scheduled sweep, sightings, steer test"]
  sw --> m["8 Meteor watch"] --> idle["Idle at Garden"]
```

A scheduled sweep or Calibrate run starts only when the camera is free; once it has started, nothing cuts it off. The Calibrate and Star sweep buttons start at once.

## Storm mode

Each radar scan (every 2 minutes) decides whether storm mode is on. `storms.py` runs it.

```mermaid
flowchart TB
  scan["Every 2 min: NWS storm cells"] --> track["merge and track against the last scan:<br/>cells of 50 dBZ or more with a steady motion"]
  track --> on{"Storm due within 60 min<br/>(path within 10 km), or a cell in view<br/>(40 km on the open side, or overhead)?"}
  on -- no --> off{"Was it on?"}
  off -- yes --> end1["Storm mode off: back to Garden"]
  off -- no --> idle(["Nothing to do"])
  on -- yes --> write["Write sky_cam_storm to InfluxDB"]
  write --> claim["Claim the camera as storm<br/>(takes it from a pass, the garden, a sweep)"]
  claim --> aim["Aim at the compass preset nearest the storm<br/>on its way in, else the nearest cell in view;<br/>re-aim at most every 5 min"]
  aim --> rate{"How often?"}
  rate -- "lightning within 10 km" --> r10["Both lenses every 10 s"]
  rate -- "storm within 30 min, or rain" --> r20["Every 20 s"]
  rate -- "otherwise" --> r60["Every 60 s"]
  rate -- "night" --> rn["Every 60 s, only with<br/>lightning within 25 km"]
  r10 --> save["Save to the NAS"]
  r20 --> save
  r60 --> save
  rn --> save
  save --> digest["Digest container makes the storm's videos<br/>(hourly) and the report's four stills"]
  digest --> grafana["Grafana's Storm pictures panel<br/>plays the videos"]
  digest --> done{"48 h after the storm: videos made<br/>and complete, report stills copied?"}
  done -- yes --> gone["The hub's Proxmox host deletes the stills<br/>the videos hold, hourly"]
  done -- no --> keep(["Kept, and checked again;<br/>30 days at most"])
```

The lightning and rain come from the Tempest through HA.

## Review, and what it teaches the tracker

Your answers in the Review tab feed two loops: a fast one that trims the very next pass's aim, and a nightly one that proposes new filter values for you to approve.

```mermaid
flowchart TB
  pass["A followed pass"] --> card["Review card: four pictures with the ring,<br/>crops, stacked picture, Claude's verdict"]
  card --> speck["Speck tracking: a speck at the same offset<br/>from the ring in 3 of the 4 pictures"]
  speck --> trust{"Claude saw a plane? Or it didn't say,<br/>and the plane was under<br/>the clouds by day?"}
  trust -- no --> notused(["Shown on the card,<br/>not learned from"])
  card --> you["You: Plane seen or No plane,<br/>and a mark on the plane"]
  you --> trackchk{"Mark moved along the<br/>plane's track?"}
  trackchk -- no --> bird(["Kept, but not used:<br/>most likely a bird"])
  trackchk -- yes --> miss
  trust -- yes --> miss["A miss: how far the plane was<br/>from the ring, across and up"]
  miss --> far{"Over 15 degrees<br/>(AIM_MISS_MAX)?"}
  far -- yes --> ignored(["Ignored: a turn,<br/>or another plane"])

  subgraph fast["Fast loop: aim feedback (aim.py)"]
    far -- no --> fb["Last 40 misses a preset;<br/>steered passes on their own"]
    fb --> trim["Once 3 agree: the next pass aims by<br/>their median (at most 3 degrees off)"]
    fb --> err["Auto zoom leaves room for<br/>the aim error the misses show"]
  end

  you --> answer["Answer onto the pass's InfluxDB point"]
  subgraph slow["Nightly refit, 3 AM or Refit filters (calibrate.py)"]
    answer --> evidence["Every answered pass, 365 days<br/>(queue plus InfluxDB)"]
    evidence --> rules["Rules: MIN_PX, AIRCRAFT_KM, AIM_MARGIN<br/>from seen versus unseen clear-sky passes"]
    rules --> prop["Proposals on the Calibrate tab"]
    prop --> decide{"You approve?"}
    decide -- yes --> live["Into the filter at once;<br/>can be rolled back"]
    decide -- no --> week(["Not proposed again for a week"])
  end
```

With the lidar skyline built, the camera's aim (presets, north offset, middle, tilt scale) and the rooftop line come only from camera versions ([Calibration](#calibration)), so the nightly refit proposes only the filters. Only your answers count, never Claude's.

## Calibration

Where the camera really points, from observations with a known true direction. One joint fit makes a proposed camera version; nothing the tracker aims with changes until you approve it. `sweeps.py` runs the jobs, `calibration.py` is the workflow, `calfit.py` the fit, `geometry.py` the camera model and `lidar.py` the skyline.

### Triggers and observations

```mermaid
flowchart TB
  subgraph triggers["What starts a Calibrate run"]
    btn["Calibrate button"]
    clear["Clear morning: no broken or overcast deck,<br/>sun 15 degrees up, before noon, not yet today,<br/>a preset's composite short of 5 runs"]
    weekly["Weekly, once the composites are full<br/>(SWEEP_DAYS)"]
  end
  lidar{"Lidar skyline built?"}
  btn --> lidar
  clear --> lidar
  weekly --> lidar
  lidar -- no --> nolidar(["Fails: build the lidar skyline first"])
  lidar -- yes --> sweep["Guided sweep (job calibrate):<br/>each sky preset at the top tilt and tipped down,<br/>both lenses at each stop, then the zoom ladder"]
  sweep --> keep["Keep each still: last 5 runs<br/>from the same spot per preset"]

  subgraph obs["Observations for the fit"]
    stills["Kept stills traced afresh:<br/>where the sky ends in each column"]
    comp["Composites from the 3rd run:<br/>the edge most runs agree on<br/>(clouds move, rooftops don't)"]
    claudelook["Claude looks once at each kept still:<br/>columns it disagrees with are dropped"]
    chim["Lidar chimneys found in the trace"]
    stars["Star sweep, clear dark night<br/>every 3 days: stars, planets, Moon"]
    sights["Sun and Moon sightings:<br/>clear sky, camera free, every 30 min"]
    ties["Tie points you place<br/>in the 3D view"]
    pairs["Overlap matches: the same spot<br/>in two neighboring stills"]
    zoomlad["Zoom ladder, 1x to 6x: each still matched<br/>onto the one below gives every step's<br/>width, middle and distortion"]
  end
  keep --> stills
  stills --> comp
  comp --> claudelook
  stills --> chim
  claudelook --> fit(["The fit, below"])
  chim --> fit
  stars --> fit
  sights --> fit
  ties --> fit
  keep --> pairs
  pairs --> fit
  keep --> zoomlad
  zoomlad --> fit
  fitagain["Fit again button"] --> fit
```

### The fit, the checks and the proposal

```mermaid
flowchart TB
  enough{"6 points or<br/>150 skyline columns?"}
  enough -- no --> waitmore(["Wait: says how many more"])
  enough -- yes --> start["Start from the approved camera"]
  start --> gate["Cloud gate: drop columns more than<br/>2 degrees off each still's own rooftop line"]
  gate --> lm["Joint fit of both lenses: robust least squares<br/>over the terms the data can tell apart;<br/>the wide lens as an offset on the head"]
  lm --> odd["Leave out stills that don't fit<br/>with the rest, and fit again"]
  odd --> moved{"Lens spot moved 0.3 m or more,<br/>and rebuilds on here?"}
  moved -- yes --> rebuild["Rebuild the lidar skyline there<br/>(its own service)"]
  rebuild --> lm
  moved -- no --> checks{"Checks: terms within physical bounds, and<br/>held-out miss 1 degree or less, or 1 degree<br/>better than the camera in use, or the zoomed<br/>pictures fixed with the rest no worse, or the wide<br/>lens on the head for the first time, no worse"}
  checks -- fails --> roofmoved{"Rooftop line from the<br/>lidar moved anyway?"}
  roofmoved -- no --> keepit(["Verdict keep: the camera in use stays"])
  roofmoved -- yes --> waiting
  checks -- passes --> waiting{"A version already waiting,<br/>and this run was automatic?"}
  waiting -- yes --> held(["Held: the result is noted; the waiting<br/>version is neither replaced nor withdrawn"])
  waiting -- "no (or Fit again, Calibrate button)" --> propose["Proposed camera version N: the new fit,<br/>or the camera in use with the new rooftop line"]
  wedge["Wedge set by hand on the Calibrate tab"] --> wedgev["The camera in use with that wedge"]
  wedgev --> propose

  propose --> review["Calibrate tab: the stills with the fit's<br/>overlay, the numbers against the camera in use"]
  review --> choice{"You"}
  choice -- Approve --> approve["Version N becomes the camera in use"]
  choice -- Reject --> reject(["Proposal dropped"])
  rollback["Roll back to any earlier version"] --> site
  approve --> site["The lens position goes into site.json,<br/>the one core config"]
  site --> handover["Hand over: north offset, middle, tilt scale,<br/>zoom profile and preset bearings into the sky model"]
  handover --> roof["Rooftop line set: the lidar skyline seen from<br/>the approved lens spot, raised to what the<br/>kept stills show"]
  roof --> relocate["Lens moved 0.3 m or more?<br/>Rebuild the lidar skyline there,<br/>where rebuilds are on"]
  relocate --> inuse["geometry.in_use: steering, review rings,<br/>plane sizes, overlays, the pass filter,<br/>sightings and the 3D view all use it"]
```

The lidar rebuild runs as a service of its own, and it's off on the Pi for now to save memory, so the skyline stays as it was built before the move. Overlap matches tie neighboring stills to each other where they overlap, so they pin the pan scale, roll, lens width and distortion without the lidar; the lidar and the stars still set north. The rooftop line changes only on Approve, Roll back, or a lidar rebuild; between those, the 2 minute tick leaves it alone. A wedge set by hand is a camera version like any other: it waits for Approve, and the next Calibrate fits the real wedge from there. A restart keeps a waiting proposal that passed the checks when it was made, including one offered as an improvement. The page's nudge arrows only check how far off a still looks; they don't change the camera.

## The night sky

After dark, when the tracker drives the camera. `orbits.py` works out the passes and `nightsky.py` shoots them.

```mermaid
flowchart TB
  tick["Night sky loop"] --> clouds{"Dark (sun 6 degrees down),<br/>clear at the airport,<br/>no storm due or in view?"}
  clouds -- no --> rest(["Skip"])
  clouds -- yes --> plan["Every 10 min, SGP4 over CelesTrak's stations<br/>and visual group: who crosses the camera's sky in the<br/>next hour, sunlit, magnitude 3.0 or brighter"]
  plan --> sat{"A pass due in 20 s?"}
  sat -- yes --> claimsat["Claim the camera as satellite"]
  claimsat --> shoot["Nearest preset at 1x, a still every 2 s<br/>until it leaves (3 min at most)"]
  shoot --> trail["Trail picture, speck check,<br/>sky_cam_satellite to InfluxDB"]
  sat -- no --> watch{"Meteor watch on,<br/>and the camera free?"}
  watch -- yes --> met["Rest on W at 1x, a still every 3 s;<br/>a thin straight streak is a meteor"]
  met --> burst{"More than 5 streaks<br/>in 10 min?"}
  burst -- yes --> pause(["Rest 30 min: insects or rain"])
  burst -- no --> savem["Save with the still before;<br/>sky_cam_meteor to InfluxDB"]
  watch -- no --> garden(["Garden: the critter push watches it"])
```


## Deploys and health

A merge to main reaches the camera within about 5 minutes, and rolls itself back if the new release isn't healthy. The watchdog then keeps checking that nothing has quietly stopped.

```mermaid
flowchart TB
  merge["Merge to main"] --> timer["Autodeploy timer on the Pi,<br/>every 5 min: pull main"]
  timer --> changed{"the tracker's code changed?"}
  changed -- no --> nothing(["Nothing to do"])
  changed -- yes --> on{"A calibration fit running?"}
  on -- yes --> off(["Wait: the next run deploys it"])
  on -- no --> release["A new release, beside the old one"]
  release --> check{"It imports, and one<br/>round runs (--once)?"}
  check -- no --> fail(["Deploy fails; the old release keeps running"])
  check -- yes --> switch["Point the current link at it,<br/>restart the tracker"]
  switch --> healthy{"Healthy within 90 s?"}
  healthy -- no --> back["current goes back to the release before;<br/>that commit isn't tried again"]
  healthy -- yes --> running["Running: the page shows the new version"]

  running --> wd["Watchdog, every minute"]
  wd --> checks{"ADS-B feed, InfluxDB writes,<br/>camera answering and moving,<br/>radar scans, tracker loop,<br/>background loops, state files"}
  checks -- "a check starts failing" --> push["Webhook to HA: phone push;<br/>again every 12 h while it lasts"]
  checks -- "working again" --> okpush["A working again push replaces it"]
  hb["Moon heartbeat every 5 min"] --> silent{"HA hears nothing<br/>for 20 min?"}
  silent -- yes --> trackersilent["HA pushes tracker silent"]
```

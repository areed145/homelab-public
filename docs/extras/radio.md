# Radio (ADS-B and APRS)

Two of the spare Raspberry Pis are radio receivers. **Status (Dec 2026):** ADS-B and the APRS iGate are running and feeding InfluxDB, Grafana and the personal site, on temporary indoor antennas. The coax for the aircraft antenna, a 2 m antenna with its coax and pigtail, and an arrestor for the aircraft line were ordered Dec 13 (most arrive Dec 15–17, the pigtail around Jan 1; see the [parts list](../bom.md)); 433 MHz, UAT and HF come later.

**Antennas matter most:** attic or roof, short coax (LMR-240 up to about 30 ft, LMR-400 beyond at 1090 MHz), a lightning arrestor on each outdoor line, bonded to the house ground.

## radio1: aircraft (ADS-B, and later UAT)

- Flash the [adsb.im](https://adsb.im) image, plug in an **ADSBexchange Blue** stick (amplifier and 1090 MHz filter built in), set the location and antenna height, and turn on the feeders you want (FlightAware, Flightradar24, ADSBExchange, airplanes.live). Feeders get upgraded FlightAware accounts.
- A dual-band **1090/978** antenna, mounted high with a clear sky view.
- **Later:** an **ADSBexchange Orange** stick on a short USB extension for **978 MHz UAT**, where many small private planes are, fed from the same antenna through a splitter.
- **Into [Grafana](../data/grafana.md):** Telegraf inside the InfluxDB container pulls the decoder's aircraft JSON every 10 seconds into an `adsb` bucket, so the adsb.im image stays stock. The Radio dashboard opens with three stats read straight from the bucket (aircraft now, farthest today, planes today), then two of the repo's own panel plugins: an aircraft map that is always live (the planes in the air now, each with its last 30 minutes of track as a dashed line ending in an arrowhead, colored by altitude, with an airports layer) and a coverage map (positions per small grid cell over the dashboard's time range, interpolated by kriging into smooth contours). Both sit on a dark basemap: Esri's keyless one, or CARTO's when a key is set. Center the maps deliberately approximately; give adsb.im the exact location instead.
- **Into the personal site:** its ADS-B page reads the same JSON every 5 seconds for live planes (with a Live button to jump back to now), a 2D/3D track map, range and altitude charts, and a long-distance log. A card on the site's home page shows the ADS-B summary too. A **Hide overflights** box (Dec 13, 2026) drops the flights just passing through, so the local traffic stands out: a flight counts as passing through when most of its points (the 10th percentile) are at 10,000 ft or more, the middle 80% of its altitudes span 8,000 ft or less, it flew straight (its ends at least 80% of its path's length apart), and it was never seen on the ground. The first version wanted every point above 18,000 ft and within 3,000 ft, which hid only 238 of a day's 745 flights; tuned on that day's real tracks, the looser rule hides 539, and most of what's left is low traffic near the weekend home. A one-time script copied InfluxDB's earlier positions into it. The web container's firewall allows exactly that one address and port on the LAN.

## radio2: APRS iGate and 433 MHz sensors

- Two **Nooelec NESDR SMArt v5** sticks (narrow enough to sit side by side, 0.5 ppm TCXO). Name them so they don't swap: `rtl_eeprom -d 0 -s aprs`, the other `ism`.
- **APRS iGate, receive only,** with Direwolf. Use your own callsign with a free SSID:
  ```bash
  sudo apt install -y direwolf rtl-sdr
  rtl_fm -d aprs -f 144.39M -s 22050 - | direwolf -c ~/direwolf.conf -l /var/log/direwolf -r 22050 -D 1 -
  ```
  ```text
  MYCALL <CALLSIGN>-10
  IGSERVER noam.aprs2.net
  IGLOGIN <CALLSIGN>-10 <APRS-IS passcode>
  PBEACON sendto=IG delay=1 every=30 symbol="igate" lat=<lat> long=<long> comment="RX-only iGate"
  ```
- **APRS into InfluxDB:** a small Python service reads Direwolf's packet log and writes every decoded packet to an `aprs` bucket. The dashboard maps stations, compares direct against digipeated packets per hour, and tracks the farthest direct station per day. The iGate's exact coordinates stay on the Pi.
- **433 MHz sensors:** `rtl_433 -d :ism -F mqtt://<ha-ip>:1883,user=<u>,pass=<p> -M newmodel` into HA's Mosquitto broker. Neighbors' weather stations and tire sensors show up too.
- **Later:** HF WSPR/FT8 receive-only spotting, or a digital voice hotspot.

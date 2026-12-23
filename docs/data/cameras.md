# Cameras

**eufy** cameras on a HomeBase 3 at the [weekend home](../houses/weekend-house.md) (a solar SoloCam, three indoor cameras) and one at the [main home](../houses/main-house.md). Local storage on the HomeBase, **no subscription**. The Reolink camera on the main home's shed is separate: see [Sky Cam](sky-cam.md).

- **Into [Home Assistant](../automation/home-assistant.md):** the Eufy Mega Security integration from the Marketplace, signed in with a **separate eufy account** that the main account shares devices with. eufy asks for an emailed code the first time.
- **Into [Apple Home](../automation/apple-home.md):** through HA's HomeKit Bridge, one accessory per camera.
- **Frigate: not planned.** The cameras' own event pictures turned out to be enough.

## Event pictures, saved and described

1. In the eufy app, set each camera's notification to **Include Thumbnail**, so every detection comes with a picture (HA's `image.<camera>_last_event_image`).
2. A NAS share mounted in HA over NFS (as Media storage) at `/media/snapshots`.
3. An HA automation saves each new event picture as `<camera>/<date>/<time>-<person|vehicle|pet|motion>.jpg`, and deletes pictures older than 30 days.
4. The same share is mounted read-only into the web container (for the digest) and the [Grafana](grafana.md) container.
5. The **[daily digest](digests.md)** matches pictures to detections, shows a few in the email, and Claude says what's in them ("a delivery van at 2:14 pm"). Its prompt explains what each camera sees, because the pictures alone mislead: the owner's own pickup (arriving means the owner is coming home, not a visitor), the neighbor's minivan, and the doorbell's view, where only someone on the front walk on the camera's side of the railing came to the door. Someone behind the railing is walking through the side gap between the houses. These were added after a digest called both visitors (Dec 13, 2026), and the weekly digest corrects a daily one that got it wrong.
6. Grafana's **house timeline** panel puts a dot on each camera's detection row for every picture; hover for the picture, click for full size. Pictures are matched to detections by camera and time window, since there's no shared event id.

!!! note "Privacy"
    Describing the pictures means sending them, passers-by included, to an AI API. That was a deliberate choice. Make it on purpose if you copy this.

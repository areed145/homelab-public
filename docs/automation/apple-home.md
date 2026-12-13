# Apple Home and HomeKit Bridge

Apple Home stays the everyday interface at both homes: the Home app, Siri, the HomeView, automations everyone in the house already knows. [Home Assistant](home-assistant.md) sits beside it.

**The rule for each device:**

1. If it speaks **Matter** or native **HomeKit**, pair it **straight to Apple Home**, then share it to Home Assistant (Matter multi-admin).
2. If it's a hub with its own HomeKit support (Hue Bridge), pair the hub to Apple Home and add it to HA separately.
3. Anything else goes into HA and is exposed to Apple Home through **HA's HomeKit Bridge**.
4. **Retire Homebridge** once nothing depends on it (done at the weekend home on Dec 12, 2026).

## Retiring Homebridge

Homebridge carried 37 accessories at the [weekend home](../houses/weekend-house.md): every Hue light (as one plugin), the weather station, and a duplicate of the sprinkler controller. It was retired on Dec 12, 2026, and its Pi now runs the ADS-B receiver.

| Was in Homebridge | Now |
| --- | --- |
| Hue lights | Hue Bridge paired directly to Apple Home (through the Hue app's Matter link; the old HomeKit code no longer works) |
| Rachio | Already direct; the Homebridge copy is dropped |
| [Tempest](../data/weather.md) | HA → HomeKit Bridge |
| [eufy](../data/cameras.md) cameras | HA → HomeKit Bridge, one accessory per camera (cameras need their own bridge entry) |
| Garage door (after the ratgdo) | HA → HomeKit Bridge |

The HomeKit Bridge config is one package with an explicit include list, so nothing shows up in Apple Home by accident. Pairing codes are never in Git; they reappear in HA's notifications after every restart until paired.

## Moving without losing names, rooms, scenes or automations

Apple Home has no export of its own, so start with the free version of a backup:

- **Screenshots** of every room, scene and automation in the Home app.
- **A photo of every accessory's setup code** (on the device, its box or its manual), kept somewhere you'll find it.
- **Make every automation act through a scene,** so there are fewer things to recreate.

That's enough to rebuild by hand. For a big move, such as replacing a bridge that carries dozens of accessories, or rebuilding a whole home, [Controller for HomeKit](https://controllerforhomekit.com/) can do the re-assigning for you. It's now a subscription: Essentials is $4.99 a month or $39.99 a year, Plus is $8.99 a month, $79.99 a year or $179.99 for life (App Store prices, December 2026). Backup and restore are in both tiers, so one month of Essentials covers a move; cancel it afterwards.

!!! note "Worth it?"
    It was used for the moves on this site and worked, but it's expensive for what it does, and beyond the moves it wasn't much use. Most of its value is in the restore step below.

With Controller:

1. **Back up** the home in Controller before touching anything.
2. Pair the replacement (new device, or the same device through a new path).
3. Remove the old accessory.
4. In the backup, **Assign Accessories**: map each old accessory to its replacement.
5. **Restore Home.** The new accessory takes the old one's name, room, scenes and automations.
6. Take a fresh backup.

Controller can't restore automations that act on devices directly, only ones that act through scenes; another reason to use scenes.

!!! warning "Adding accessories needs you on site"
    Apple Home only adds accessories from an iPhone or iPad on the same network. Not from the Mac's Home app, and not over [Tailscale](../platform/remote-access.md). Batch these for a visit.

## Rebuilding a home you don't own

The [main home](../houses/main-house.md)'s Apple Home belonged to someone else's Apple ID (you were only an admin), and Apple has no way to transfer ownership. The fix is to rebuild:

1. Screenshots of the old home, and a photo of every accessory's **setup code**, while everything still works (or a Controller backup, with the codes scanned into it).
2. Add a new home with you as owner. Check the Apple TV and HomePod list as hubs for it.
3. Move each accessory: reset its HomeKit pairing (in its own app or on the device), add it to the new home.
4. Recreate rooms, scenes and automations from the screenshots, or restore them from Controller's backup with **Assign Accessories**.
5. Invite the household; the old owner deletes the old home.

## Thread

Apple TVs, HomePods and recent eeros are all Thread border routers. To give Home Assistant the same Thread network: HA iPhone app → Settings → Thread credentials → sync → *Transfer to Home Assistant*, then set it as preferred under Settings → Thread. Mains-powered Thread devices (Eve plugs, Water Guards) also extend the mesh, which helps reach an attic or a garage.

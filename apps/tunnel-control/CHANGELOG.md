# What's new in Tunnel Control

<!-- Written by tools/publish from CHANGELOG.json. Do not edit: the next release replaces it. -->

[About Tunnel Control](README.md) · [All apps](../../README.md#the-apps-and-projects)

## 1.9.2 · 29 December 2026

**No more blank Terminal windows**

- Fixes the blank Terminal windows that piled up while the Dell was asleep or off.
- A tunnel shows as connected only once SSH has really logged in, not three seconds after it starts.
- While the Dell is away, one tunnel checks for it instead of all of them; the others reconnect as soon as it answers.

## 1.9.1 · 23 December 2026

**Kept in step with the public Tunnel Control**

- Built from the latest public Tunnel Control, with an updated Windows system library.
- Nothing changes in how it looks or works.

## 1.9.0 · 23 December 2026

**Built from the public Tunnel Control**

- Now built from the open-source Tunnel Control, with this PC's settings laid on top: nothing changes in how it looks or works.
- Turning updates off now shows 'Updates are off' instead of an error.
- Refuses to install over a newer copy unless you run it with -force.

## 1.8.0 · 18 November 2026

**Updates from GitHub**

- Looks for new versions on the public releases page on GitHub first, and checks every download's size and fingerprint before installing it.
- If GitHub cannot be reached it still updates from the Dell, as before.
- The update message says where the new version came from.
- An older download never replaces a newer install unless you run it with -force.

## 1.7.1 · 18 November 2026

**Tidies up after older versions**

- Removes what older versions left behind: old copies in your bin folder, the downloaded installer, old data folders and old start-up entries.
- Shortcuts that pointed at an old copy now open the installed one.
- Tells Claude Control it is installed, so the board menu shows its version.

## 1.7.0 · 18 November 2026

**Installs like a normal Windows app**

- Moves itself to your Programs folder and appears in Settings › Apps › Installed apps, with an Uninstall button.
- Adds a Start menu entry under One Development.
- New Tools › Start with Windows; it replaces the old logon task, which had stopped working.

## 1.6.0 · 17 November 2026

**New look**

- New colours and styling, with an overview strip and a two-minute traffic chart.
- Animations show real traffic and health checks on each tunnel.

## 1.5.1 · 17 November 2026

**First update through the updater**

- A small release to prove the built-in updater works from start to finish.

## 1.5.0 · 17 November 2026

**Built-in updater**

- Checks for new versions and installs one when you click Update, then restarts itself into it.
- If a new version will not start it goes back to the previous one by itself; Help › Roll back does it by hand.

## 1.4.2 · 17 November 2026

**Tidier tunnel tables**

- The tunnel tables' columns now line up.
- Shorter About text.

## 1.4.0 · 17 November 2026

**Renamed to Tunnel Control**

- Rojo Tunnel Monitor is now Tunnel Control. Your tunnels and settings came across.

## 1.3.6 · 9 November 2026

**Avatar Showroom tunnel**

- Adds the Avatar Showroom stage's port to the starting tunnel list.

## 1.3.5 · 9 November 2026

**Stage ports**

- Adds the lab's stage ports to the starting tunnel list.

## 1.3.4 · 8 November 2026

**Menus and Options**

- Proper Windows menus and an Options dialog.
- Choose what closing and minimising do (hide to the tray or not).

## 1.2.2 · 7 November 2026

**Groups and connection tests**

- Tunnels in groups, traffic counters, a Test connection button and the tray icon.

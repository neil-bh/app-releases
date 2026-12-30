# What's new in RBV Control

<!-- Written by tools/publish from CHANGELOG.json. Do not edit: the next release replaces it. -->

[About RBV Control](README.md) · [All apps](../../README.md#the-apps-and-projects)

## 1.6.2 · 27 December 2026

**Tabs: no false error after a tab closes**

- Opening Tabs after a page was closed no longer leaves "The console stream stopped: websocket upgrade refused" at the bottom of the window. It was harmless: the app was looking at the closed tab for a moment.
- If the tab you are watching is closed, the console moves to a tab that is open. A real fault is still shown.

## 1.6.1 · 23 December 2026

**New app icon**

- The app icon is now the orange browser window with an eye, the same mark as the project's public page. It replaces the blue window with a lens.
- In small places (the taskbar at normal size, the tray) the icon is the eye alone, so it stays clear. The tray's status dot is unchanged.

## 1.6.0 · 23 December 2026

**Built from the shared core**

- RBV Control is now built from the open core with this setup's own settings laid over it. It should look and work as before.
- When the link is down, the hints point to RBV Control first; the manual SSH forward is marked as having no permission prompt.
- The journey's password note says what really happens: sign-in forms are checked in memory on this laptop and never stored or sent.

## 1.5.0 · 3 December 2026

**Tidier docked Logs and Tabs**

- Docked, the Logs page keeps its filters on one scrolling row, puts search beside the level, and fits its buttons on one line, so more of the log shows.
- On the Tabs page the console box says what to do (pick a tab) or that nothing has come in yet, instead of staying blank.

## 1.4.0 · 18 November 2026

**Updates from GitHub**

- Looks for updates on the public app-releases page on GitHub first, and on the server when GitHub can't be reached.
- Every download is checked (size and fingerprint) before it is installed; a mismatch is refused and said plainly.
- Settings › Updates and Advanced › Logs say where the update came from.

## 1.3.0 · 18 November 2026

**Old copies cleaned up, shows as installed**

- Removes leftovers of earlier installs each time it starts: old downloaded or unzipped copies in Downloads and on the Desktop, RBV Browser.bat, old shortcuts, and a startup entry pointing at an old copy. Each one is listed in Advanced › Logs.
- Your browser logins and settings are never touched.
- Tells Claude Control it is installed, so the Apps menu shows it with its version.

## 1.2.0 · 18 November 2026

**Installed like any Windows app**

- Listed in Settings › Apps as RBV Control by One Development, with the version that is running.
- The Start menu entry is now in a One Development folder.
- Uninstall from Settings › Apps removes it cleanly; your settings and browser logins are kept.

## 1.1.0 · 16 November 2026

**Claude can read web pages on its own (server only)**

- Claude can read a web page's text with a real browser on the server, without your laptop. It never tries to get past a site's bot or login wall.
- Nothing changed in the app itself, so there was no app update for this version.

## 1.0.0 · 14 November 2026

**The first major release**

- 0.13.0 as you accepted it on Windows, released as 1.0.0.

## 0.13.0 · 14 November 2026

**Restore brings the browser back**

- Restoring the docked panel from the taskbar brings the browser back and docks to it again.
- The Connection page shows the link as three stations on one rail that light up when connected.
- The app says "the server" everywhere it used to say "the Dell".

## 0.12.0 · 14 November 2026

**X quits, minimise together**

- The window's X quits the app, after asking.
- Docked: minimising the panel or the browser minimises both.
- Dropdowns are readable in dark mode, and the live view can be closed.

## 0.11.0 · 14 November 2026

**One install, updates from the server**

- The app installs itself to one place, so Windows keeps your taskbar and tray choices across versions.
- Updates come from the server with the Update button. No more downloading zips.

## 0.10.0 · 14 November 2026

**Hide the browser, live view**

- Hide browser takes the browser off screen while the app shows a live view of it.
- Quitting the app closes the RBV Browser too.

## 0.9.0 · 14 November 2026

**Opens docked**

- The app opens as a slim panel beside the browser, and every page fits that width.
- Home shows a live view of the browser.

## 0.8.0 · 14 November 2026

**Dock beside the browser**

- The panel can dock to the side of the browser and follow it.
- The emblem on Home shows when the link is up and when data is moving.

## 0.7.0 · 14 November 2026

**The browser journey**

- A record of what happened in the RBV Browser (tabs, sites, sign-ins, downloads) and whether you or Claude did it.

## 0.6.0 · 14 November 2026

**RBV Control with a permission gate**

- RBV Control asks you before Claude can use your browser: Off, Ask first, or Always.

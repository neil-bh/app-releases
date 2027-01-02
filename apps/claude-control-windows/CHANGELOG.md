# What's new in Claude Control for Windows

<!-- Written by tools/publish from CHANGELOG.json. Do not edit: the next release replaces it. -->

[About Claude Control for Windows](README.md) · [All apps](../../README.md#the-apps-and-projects)

## 1.8.0 · 2 January 2027

**Wake the Server, with a countdown**

- Send wake signal is now Wake the Server. A ring counts down to when the server should be back, longer when it was probably switched off, and Claude Control opens as soon as it answers. It learns from each real wake, and Stop waiting ends the countdown.
- If the server goes to sleep while you are using the app, the window now says so and offers to wake it, then returns to the page you were on. If you have typed something you have not sent, the page stays where it is.
- Connection problems are explained in plain words, with the technical details under Help with a problem. You can change the server's address there too, even while the server is down.
- The tray menu is much shorter: Open Claude Control, Settings…, About and help… and Quit, with no submenus. Wake the Server, Sign in, a session that needs you and new files appear above them only when they apply. The switches are in Settings, and About and help… has them too, with Check for updates, Sign out, and Tunnel Control and RBV Control when they are installed, even while the server is asleep. Signing out while the server is away finishes as soon as Claude Control next opens, and the page says so until then. Right-clicking a page no longer brings up the browser's menu, except on selected text, in text boxes and in the terminal.

## 1.7.16 · 30 December 2026

**The original icon, full size**

- The app's icon is Claude Control's own again, large and clear, without the Windows badge in the corner. If Windows still shows the old one on a pinned button, unpin it and pin it again.

## 1.7.15 · 29 December 2026

**Send wake signal**

- The Wake button and tray row now say what they do: Send wake signal. Once it has gone out they say so while Claude Control is given up to 3 minutes to answer.

## 1.7.14 · 27 December 2026

**Maintenance update**

- The parts the app is built from are brought up to date (the window toolkit, Wails, moves to 3.2.0). Nothing looks or works differently.

## 1.7.13 · 25 December 2026

**A shorter tray menu**

- The tray menu is shorter: sign-in, Tunnel Control, RBV Control, Check for updates and About now sit under More (was Settings), "Shared with you" is just Files, and the sessions-waiting line only shows when more sessions wait than have their own row.

## 1.7.12 · 25 December 2026

**Wake your server**

- When Claude Control cannot be reached, the launcher page and the tray menu now offer Wake. It sends the wake signal over your home network, and through Home Assistant when you are away if that is set up. Connect once at home first so the app learns how to wake it.

## 1.7.11 · 24 December 2026

**Its own icon**

- Claude Control for Windows now has its own icon: CC on a blue ground with a window badge, so it is easy to tell apart from the Android app.

## 1.7.10 · 27 November 2026

**CC is the app icon**

- The app, taskbar, Start menu and title-bar icon is now CC, Claude Control's new face, matching the board.

## 1.7.9 · 25 November 2026

**Detached views close properly**

- In a detached view the Back button is now Close and closes only that window, rather than taking it back to the Overview.

## 1.7.8 · 24 November 2026

**Safer uninstall**

- The uninstall question now has No as the default, so pressing Enter keeps Claude Control installed.

## 1.7.7 · 24 November 2026

**Safer address change**

- Changing the Claude Control address now asks with an OK and Cancel box where Cancel is the default, so pressing Enter keeps your current address.

## 1.7.6 · 24 November 2026

**Settings finally reaches the app**

- Fixed: the Windows rows in Settings, including the Claude Control address, never appeared because the app refused the page's request. They show now.

## 1.7.5 · 24 November 2026

**Change the address in Settings**

- Settings now has a Claude Control address row. Pressing Save asks, and Windows shows its own Change or Cancel box before anything is saved; Change restarts the app on the new address and you sign in again there.

## 1.7.4 · 24 November 2026

**A shorter address**

- A new install now opens Claude Control at cc.example.com. If you already set an address, nothing changes.

## 1.7.3 · 23 November 2026

**Tidier inside**

- No visible change: the app's code is reorganised so later updates are safer and quicker to make.

## 1.7.2 · 23 November 2026

**A lighter tray icon**

- The tray icon is drawn once per state instead of every second and a half while a session is working, which saves CPU.
- The check for the old PowerShell tray no longer runs at every start once it has found nothing.

## 1.7.1 · 22 November 2026

**A small build to show the update bar**

- No visible change to the app itself. This build exists so the update bar (a coloured strip at the top that says a newer version is ready) can be seen working in Windows too.

## 1.7.0 · 21 November 2026

**Detached views are real windows**

- The pop-out buttons on Claude Control's cards (Tower, Live feed, Office, Sessions, Orbits) now open a window of their own instead of sending you to your browser. Drag it to another monitor or a TV, snap it to a screen edge with Win+arrow keys, and minimise the main window: the detached views stay where they are.
- Press F11 (or the small button that shows when you move the mouse) to make a view full screen on the monitor it is on; Esc leaves full screen. In full screen the mouse pointer hides after a few seconds and the screen is kept awake, so it suits a TV.
- Each view remembers where it was, which monitor, and whether it was full screen, and comes back there next time. If a monitor has been unplugged it opens on a screen you still have. Opening a view that is already open brings it to the front.
- The tray menu has a Detached views list (bring to front, close, close all, always on top). Closing the main window keeps the app running in the tray while any detached view is open.

## 1.6.0 · 21 November 2026

**One Claude Control icon**

- The app, title bar, taskbar and shortcut icons are redrawn from the one Claude Control mark, so they match the page header, the browser tab and the Android app exactly (the tray's number tiles are unchanged).

## 1.5.0 · 21 November 2026

**Settings in one place**

- Close to tray, start with Windows, alerts and quiet hours are now in Claude Control's one Settings page, in the same style as everything else. The tray menu still works.

## 1.4.1 · 20 November 2026

**Safer sign-in**

- The app now forgets this PC's sign-in only when Claude Control says it was revoked. A hiccup on the server no longer signs the PC out: you see a calm Can't confirm you right now, try again, and stay signed in.
- The sign-in is never sent to a different address if Claude Control redirects a request.
- Nothing changes while Claude Control's sign-in is off.

## 1.4.0 · 20 November 2026

**Signs in to Claude Control**

- When Claude Control asks this PC to sign in, a small window opens. The first time it asks for the code from the server; after that it shows a short code to approve from a device that is already signed in.
- The sign-in is kept safely for your Windows account only, and the tray menu shows when you are signed in, with Sign out.
- Things that need your authenticator code, like updating the app, now ask for the 6-digit code.
- Nothing changes while Claude Control's sign-in is off.

## 1.3.4 · 19 November 2026

**Called Claude Control everywhere**

- Messages, settings and screens now say "Claude Control" where they used to say "the board".

## 1.3.3 · 19 November 2026

**Paste works in the terminal and Files**

- Paste from the clipboard now works in the terminal and Files.
- The start-up screen no longer flashes inside the terminal.

## 1.3.2 · 19 November 2026

**A simpler tray menu**

- The temporary Remove old web-app installs item is gone.

## 1.3.1 · 19 November 2026

**Calmer tray, a friendlier start-up, one toast for many**

- The tray icons carry a small dot: orange when a session waits on you, a hollow ring when the board cannot be reached; nothing when all is quiet. The tooltip says how many wait (and for how long, the oldest) and how many are working.
- Several sessions needing you at once give one notification listing them, and every session or usage notification has an Open button. Set quiet\_hours (start and end, such as 22:00 and 07:00) in settings.json to hold notifications back at night; the tray icon still shows them.
- The start-up screen has a new three-dot animation, says it is connecting to your board, counts down to its next try (3 seconds growing to 30), and lists what usually fixes it. A calm loading veil covers the window while the board page loads.
- The microphone is allowed for the board's Voice and Ask bar without a prompt each time; camera, location, notifications and clipboard reading are refused rather than asking again and again.
- The window's place and size are saved shortly after you move or resize it, not only when you close it.

## 1.3.0 · 19 November 2026

**Open Tunnel Control and RBV Control from the tray**

- The tray menu is tidier: settings, board address and clean-up moved into a Settings submenu; the common actions stay on top.
- The tray menu lists Tunnel Control and RBV Control when they are installed on this PC, shows when each is running, and opens it with one click. Apps that only exist on Android (CC Companion) are never offered here.
- Sessions waiting on you appear in the tray menu, and clicking one (or its notification) opens that session's page.
- The 5-hour tray icon pulses gently while a session is working, and is still when nothing is.
- The start-up screen fades in, announces connection problems to screen readers, and respects Windows' reduced-motion setting.

## 1.2.1 · 18 November 2026

**Tells the board which apps are running**

- Claude Control now shows Tunnel Control as Running while it is open on this PC. Its SSH forwards leave nothing on the server to see, so this app tells the board instead.
- RBV Control shows as running even when its tunnel to the server is down, and says so.
- The PC is checked every 2 minutes. While an app is open it is reported again every 5 minutes, so after the PC sleeps it stops showing as running within about 12 minutes.

## 1.2.0 · 18 November 2026

**Updates from GitHub; tray numbers stay coloured**

- Updates now come from the release feed on GitHub, so they arrive wherever the PC is, not only on your own network.
- Each download's size and SHA-256 are checked before it replaces the app, as before.
- When GitHub cannot be reached, it updates from the board on the server instead.
- The tray numbers keep their colour when no Claude session has run for a while, or the board is out of reach; they used to turn grey. The tooltip says how old the figure is, and a limit whose reset time has passed shows 0%.

## 1.1.2 · 18 November 2026

**Bigger, crisper tray numbers**

- The numbers in the tray icons fill their tiles and are sharper at every display scaling.

## 1.1.1 · 18 November 2026

**Tray numbers coloured by their value**

- Both tray tiles use one colour scale: green to 50%, amber around 70% and red from 90%.
- The tooltip says which tile is the 5-hour limit and which is the weekly one.

## 1.1.0 · 18 November 2026

**Two usage numbers in the tray, and the old web app cleaned up**

- Two tray icons: your 5-hour and weekly usage, each with its own tooltip and reset time.
- Uses the board's own icon, and tells the board which family apps are installed on this PC.
- Removes the old Claude Control web-app installs and the old PowerShell tray, and never installs an older version over a newer one.

## 1.0.0 · 18 November 2026

**Claude Control for Windows**

- The board in a window of its own, with your usage in the notification area and Windows notifications when a session needs you.
- Installs itself like a normal Windows app, starts with Windows if you want, and updates itself from the board.
- Replaces the old PowerShell tray script, which it removes.

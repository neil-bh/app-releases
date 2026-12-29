# Installing Neil's Nonsense

| You have | Easiest way |
|---|---|
| **An Android phone or tablet** | [Download the `.apk`](#android-the-apk) |
| **An invitation to test on Google Play** | [Google Play](#android-google-play) |
| **An iPhone or iPad, and a computer** | [iloader](#iphone-and-ipad), then [SideStore](#keep-it-going-with-sidestore) if you want updates without the computer |
| **None of that, or no time** | [Play in the browser](https://fgn-party-game.web.app/): nothing to install, works on anything |

The download links are on [the game's page](README.md).

---

## Android: the .apk

Needs a phone or tablet with a 64-bit ARM processor, which is nearly all of them from recent years.

1. On the phone, open [the game's page](README.md) and tap **Download for Android (.apk)**.
2. Open the download from the notification, or from **Files › Downloads**.
3. The first time, Android says your browser is not allowed to install apps. Tap **Settings**, switch on **Allow from
   this source**, then go back.
4. Tap **Install**, then **Open**. If Play Protect offers to scan the app, let it.

You can switch **Allow from this source** off again afterwards.

**Updates:** the game tells you when there is a new version. Tap *Update now* and confirm.

**If it will not install**

| What it says | What to do |
|---|---|
| "App not installed" | Free up some space and try again. If it still fails, the phone may have a 32-bit processor; play in the browser instead. |
| "There was a problem parsing the package" | The download did not finish. Delete it and download again. |
| No way to allow the browser | The phone may be managed by a school, an employer or a parent. Play in the browser instead. |

## Android: Google Play

The game is in private testing on Google Play, so the link works only for people who have been invited.

1. Open **Download via Google Play** while signed in to the Google account that was invited.
2. Tap **Become a tester**, then follow the link to install it from Google Play.

Google Play then keeps it up to date. This copy and the `.apk` are separate apps: they can sit side by side, and scores do
not move between them. The Google Play copy has no Mature 18+ cards.

---

## iPhone and iPad

The game is not in the App Store. Apple still lets you install an app yourself, signed with your own free Apple Account.
This is called sideloading.

**Know this first**

- You need **iOS or iPadOS 15 or newer**, a **Windows, Mac or Linux computer** and a **USB cable** for the first install.
- With a free Apple Account the app **stops opening after 7 days** until it is refreshed. Refreshing keeps your scores.
  Deleting the app does not.
- A free account can have **3 sideloaded apps** on a device at once. SideStore counts as one of them.
- These tools ask for your Apple Account to sign the app. They are made by other people, not by us or by Apple. If you
  would rather not use your main account, make a second free one just for this.
- Get the tools only from the links here. Fake copies exist.

| Way | Good for | Refreshing every 7 days |
|---|---|---|
| **[iloader](#install-with-iloader)** | The quickest first install | Plug in and install again |
| **[SideStore](#keep-it-going-with-sidestore)** | Keeping the game, with updates, without the computer | On the phone itself |
| **[Sideloadly](#or-sideloadly)** | A Windows PC or Mac that is often on | The computer can do it by itself |

### Install with iloader

1. **On Windows,** install [iTunes from Apple](https://www.apple.com/itunes/download/win64) first; iloader needs it to
   talk to the phone. A Mac needs nothing extra. On Linux, install `usbmuxd`.
2. Install iloader from [iloader.app](https://iloader.app) or
   [its GitHub page](https://github.com/nab138/iloader/releases/latest). Those are its only official homes.
3. On the computer, download the game: **Download for iOS/iPadOS (.ipa)** on [the game's page](README.md).
4. Plug in the iPhone or iPad, unlock it, and tap **Trust** if it asks.
5. Open iloader, sign in with your Apple Account, choose your device, then choose to import an IPA and pick the file you
   downloaded.
6. Follow [Let the app open](#let-the-app-open).

### Let the app open

Once for each Apple Account, on the iPhone or iPad:

1. **Settings › General › VPN & Device Management.** Tap your Apple Account under *Developer App*, then **Trust** (on
   iOS 18 and newer, **Allow & Restart**).
2. **On iOS 16 and newer: Settings › Privacy & Security › Developer Mode**, at the bottom. Switch it on; the device
   restarts. The switch appears only once a sideloaded app is installed.

### Keep it going with SideStore

SideStore is a small app store that lives on your device. It refreshes the game and offers new versions, with no
computer after the first set-up. The device needs a passcode and Wi-Fi.

> **Known problem (29 December 2026):** some people cannot sign in to SideStore and see error **-20970**. It is
> [a fault in SideStore](https://github.com/SideStore/SideStore/issues/1861) that its makers have not closed yet, not a
> wrong password. If you meet it, use iloader or Sideloadly for now.

**Set it up**

1. Install [WireGuard](https://apps.apple.com/app/wireguard/id1441195209) from the App Store. On the device, download
   [SideStore's settings file](https://github.com/SideStore/SideStore/releases/download/0.3.1/SideStore.conf), then in
   WireGuard tap **+ › Create from file or archive**, choose it, and switch it on. It connects the phone to itself and is
   needed only while SideStore installs or refreshes.
2. On the computer, open iloader as above and choose **Install SideStore (Stable)**.
3. On the device, follow [Let the app open](#let-the-app-open).
4. Open SideStore. In **Settings › User Customizations**, switch on **EMProxy (WireGuard) Server** and restart it.
5. Sign in with the same Apple Account you used in iloader.
6. In **My Apps**, tap the **7 DAYS** counter beside SideStore to finish.

SideStore's own guide has [the full steps for each iOS version](https://docs.sidestore.io/docs/installation/install).

**Add Neil's Nonsense**

1. In SideStore, open **Sources**, tap **+** and paste this address:

   ```
   https://raw.githubusercontent.com/neil-bh/app-releases/main/apps/family-game-night-ios/sidestore.json
   ```

2. Open the source, choose **Neil's Nonsense** and install it.

New versions then show up in SideStore. Open it at least once a week, with WireGuard on, and tap **Refresh All**.

The same address works in [AltStore Classic](https://altstore.io), which does the same job with a helper app that has to
be running on your computer.

### Or Sideloadly

1. Install [Sideloadly](https://sideloadly.io) for Windows or Mac. On Windows, install
   [iTunes from Apple](https://www.apple.com/itunes/download/win64) first.
2. Download the game's `.ipa` and plug in the device.
3. Drag the `.ipa` into Sideloadly, enter your Apple Account and press **Start**.
4. Follow [Let the app open](#let-the-app-open).

Sideloadly can refresh the app before the 7 days are up, over USB or Wi-Fi, as long as the computer is on.

### What is different on iPhone and iPad

- **Invite links open the browser first.** Tap **Have the app? Open it there** to carry the room code into the app. Opening
  the app straight from a web link needs a paid Apple membership.
- **Announcements can be late.** The app looks for news now and then when iOS lets it, so a message can take a day or so, and
  may not come at all if you swipe the app away or switch off Background App Refresh.

### If something goes wrong

| What you see | What to do |
|---|---|
| "Unable to verify app", or "Untrusted Developer" | Do [Let the app open](#let-the-app-open) again, with the device online. |
| The app closes at once, or "no longer available" | The 7 days are up. Install it again the same way, over the top. **Do not delete it first**, or your scores go. |
| "Maximum number of apps" | The free limit is 3. Remove another sideloaded app. |
| The computer does not see the device | Unlock it, tap **Trust**, try another cable, and on Windows check iTunes can see it. |

## Is it safe?

Each download's size and SHA-256 fingerprint are on [its page](README.md), so you can check that the file is the one we
published. What the game stores and sends is on the [privacy page](https://fgn-party-game.web.app/privacy.html).
Something not right here? [Tell us](https://github.com/neil-bh/app-releases/issues/new/choose).

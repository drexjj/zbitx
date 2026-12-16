# Upgrading the Software

This page explains how to bring your zBitx up to date. If you only read one section, read **[The short version](#the-short-version)**.

---

## First, what are you updating?

The radio runs **two pieces of software**, and both may need updating:

| Component | Runs on | Version looks like | Where you see it |
|---|---|---|---|
| **zBitx software** | the Raspberry Pi | `zbitx v5.15s` | Menu → SETUP → *Software version* |
| **Front‑panel firmware** | the Pico behind the touchscreen | `5.16f` | Menu → SETUP → *Panel version* |

Each Pi release lists the **minimum front‑panel firmware** it needs in the release notes. If the two don't match you'll see odd behavior: missing menu items, blank fields, or buttons that do nothing.

> **Updating is not the same as reflashing.** An update keeps your SD card, settings, calibration, logbook, and macros, and only replaces the software. [Reflashing the SD card](Flashing-the-zBitx-image-To-Your-SD-Card) erases everything and starts over. You almost never need to reflash just to get a new version.

---

## The short version

| Your radio has… | Do this |
|---|---|
| Panel firmware **5.16f or newer** and Pi software **v5.15 or newer** | Tap **Menu → UPDATE**. It updates both the Pi software and the front panel for you. |
| Anything older | Do the **[one‑time catch‑up](#one-time-catch-up-for-older-radios)** below. After that, use **Menu → UPDATE** from then on. |

Not sure? Open **Menu → SETUP** and check the two version lines. If you don't see an **UPDATE** button in the menu, you're on an older version.

---

## Updating from the front panel (Menu → UPDATE)

*Requires Pi software v5.15 or newer and front‑panel firmware 5.16f or newer.*

This is the easiest way to update and the one most operators should use. It needs no computer, terminal, or VNC.

### Before you start

- The radio must be **connected to WiFi with internet access** (see [WiFi Setup](WiFi-Setup)).
- Use a **reliable power source**. A charged battery or a solid supply. The update can take a while, and the radio must not lose power partway through.
- Make sure you're not transmitting. The radio will be out of action until the update finishes.

### Steps

1. Tap **Menu**, then **UPDATE** (between CLOSE and SHUTDOWN).
2. The confirm screen checks GitHub and shows:
   - **Installed:** the zBitx software you're running now.
   - **Available:** the newest version, and how many changes it includes (or *up to date*).
   - **Front panel:** the panel firmware you have, and the newest available (or *up to date*).
3. Tap **OK** to start, or **CANCEL** to leave things as they are.
4. The panel **locks** (touch and knob are ignored) and shows progress: *Downloading from GitHub…*, *Compiling…* (the longest step), *Finishing the build…*, then the front‑panel step.
5. When it's done, the radio **reboots by itself**. The panel unlocks when the new software starts.
6. Open **Menu → SETUP** and confirm the new version numbers.

> ⚠️ **Do not power off the radio while the update screen is showing**, especially while it says *Updating the front panel*.

### What it does

- **Pi software:** if GitHub has a newer version, it downloads and rebuilds it. If you're already up to date, nothing is rebuilt.
- **Front panel:** it downloads the newest published panel firmware and, if it's different from what the panel is running, sends it to the panel over the internal I2C link. The panel checks the new firmware before installing it, so a failed transfer leaves the old firmware in place.
- **Reboot:** only if something actually changed. If both were already current, the panel tells you so and unlocks without rebooting.
- **Branch:** it updates the branch your radio is already on (normally `main`). It won't switch you to a different branch.

### Messages you might see

| Message | Meaning |
|---|---|
| *Available: can't reach GitHub* / *no answer from GitHub* | The radio has no internet connection. Check WiFi and try again. |
| *Front panel: … (no update available)* | No newer panel firmware has been published, or your panel needs a one‑time USB flash before it can be updated this way (see below). |
| *Couldn't download the front panel firmware* | The Pi software updated, but the panel firmware download failed. The panel wasn't changed. Run UPDATE again later. |
| *UPDATE FAILED. The old version is still running.* | Nothing was changed. Check WiFi and try again. |
| *BUILD FAILED. Don't restart the radio yet* | The download worked but the build didn't, and the old program was already removed. **Leave the radio on** and see [If the update fails](#if-the-update-fails). |

A full log of every update is kept on the Pi in `~/.zbitx_update/update.log`. Include it when you ask for help.

---

## One‑time catch‑up for older radios

If your radio doesn't have the **UPDATE** button yet, do these two steps once. After that, Menu → UPDATE handles everything.

### Step 1: update the Pi software

Use **either** of these:

**From the zBitx Toolbox** (no typing): open the radio's desktop through [VNC](VNC-and-Remote-Desktop), open **zBitx Toolbox**, and run **Update Manager**.

![toolboximg](ztoolbox.png)
![updatemgrimg](zupdatemgr.png)

**From a terminal on the Pi** (VNC terminal or SSH):

```console
cd $HOME/sbitx
./update
```

The script keeps your settings, downloads the latest code for the branch you're on, and rebuilds the software. The build takes several minutes on the Pi Zero 2 W. When it prints *"zbitx software has been installed successfully"*, **reboot the radio**.

### Step 2: flash the front‑panel firmware by USB (once)

Panels older than 5.16f can't receive firmware over the internal link, so the first jump to 5.16f or newer has to be done by USB:

1. Download the newest `.uf2` from the front‑panel repository's [build folder](https://github.com/drexjj/zbitxfrontpanel/tree/main/build).
2. Put the Pico into bootloader mode: depress the **tuning knob** while connecting or powering it. It appears on your computer as a USB drive called `RPI-RP2`.
3. Drag the `.uf2` onto that drive. The Pico reboots into the new firmware.

Full details are on [Installation & Flashing](Installation-and-Flashing).

### Step 3: check

Reboot, then open **Menu → SETUP** and confirm both versions. You should now see **UPDATE** in the menu.

---

## Version pairing at a glance

| Pi software | Minimum front‑panel firmware |
|---|---|
| v5.15s | 5.15f (5.16f or newer for Menu → UPDATE) |
| v5.14s | 5.15f |
| v5.12s – v5.13s | 5.14f |
| v5.08 – v5.11 | 5.11f |

The release notes (`release_notes.md` in the [zbitx repository](https://github.com/drexjj/zbitx)) are always the final word.

---

## If the update fails

The update stops at the first error and says what failed. The most common causes:

- **No internet:** the Pi can't reach GitHub. Connect to [WiFi](WiFi-Setup) and retry.
- **Out of disk space:** a full SD card can make the build fail. Free some space and retry.
- **The panel says *BUILD FAILED* or the radio won't start after an update:** the zBitx program needs rebuilding. Open a terminal on the Pi and run `cd $HOME/sbitx && ./update`, then watch for the error it stops on. Because the browser VNC button lives in the zBitx web interface, it won't be available while the radio program is down. Use **SSH** (`ssh pi@zbitx.local`) or a network VNC client instead.
- **Power dropped during the update:** run the update again, the same way.
- **Local edits:** if you changed files in `~/sbitx` yourself, the update sets them aside (`git stash`) before downloading. Your edits aren't lost, but they won't be in the new build.

If you're still stuck, ask on [Discord](https://discord.gg/tCCjw5g5Pf) and include `~/.zbitx_update/update.log` (front‑panel updates) or the terminal output (`./update`).

---

## What survives an update

Updates keep everything in `~/sbitx/data` and your macro files in `~/sbitx/web`:

- your callsign, grid, passkey, last frequency, and band‑stack memories (`user_settings.ini`)
- your PA calibration (`hw_settings.ini`)
- your logbook (`sbitx.db`)
- your macros (`.mc` files)

Backups are still cheap insurance before any big change. See [Saving Your Configuration Files](Saving-Your-Configuration-Files).

After updating, check that your **callsign and grid** are still set (Menu → SETUP) and that the radio came up on your **last frequency**. If anything came back blank, see [Troubleshooting](Troubleshooting).

---

## Update FAQ

**How often should I update?**
Whenever a new version is announced, or if you hit a bug that the release notes say is fixed. Menu → UPDATE tells you how many new changes are available.

**Do I need to update the front panel every time?**
Only when a release needs it. Menu → UPDATE checks for you and skips the panel if it's already current.

**Will updating erase my logbook or settings?**
No. Only reflashing the SD card does that.

**Can I update over my phone's hotspot?**
Yes, as long as the hotspot has internet access. Expect the download to use some mobile data.

**The Update Manager / `./update` finished, but the version didn't change.**
Reboot the radio. The new software starts on the next boot.

**I'm on a test branch. Will UPDATE move me back to main?**
No. It updates whichever branch the radio is on.

---

**Next:** [Front Panel Operation »](Front-Panel-Operation)

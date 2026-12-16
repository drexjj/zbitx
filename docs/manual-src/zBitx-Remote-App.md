# zBitx Remote App (Android)

**zBitx Remote** is a native Android app for operating your zBitx from your phone or tablet: at home over WiFi, in the field over your phone's hotspot, or from anywhere over the internet with Tailscale.

It's a fourth way to control the radio, alongside the front panel, the [web interface](Voice-and-Digital-Modes), and the [Pi desktop](VNC-and-Remote-Desktop). It uses the same connection as the web interface, so anything you change in the app also shows on the front panel.

📦 **Download and source:** [github.com/drexjj/zbitx-remote](https://github.com/drexjj/zbitx-remote)
📖 **Full step‑by‑step guide:** [Installation & Setup Guide](https://github.com/drexjj/zbitx-remote/blob/main/SETUP_GUIDE.md)

---

## What it does

- **SSB voice from your phone:** hold to talk, using the phone's microphone. The button turns red only when the radio confirms it's on the air.
- **Live receive audio**, tuned for mobile networks, and muted while you transmit.
- **Waterfall and spectrum:** tap to tune, drag to pan, and zoom with the span buttons. Your receive filter is shown in blue.
- **Frequency control:** tune with the on‑screen knob, type a frequency, VFO A/B, lock and split.
- **Radio controls:** bands 80–10 m including 60 m, all modes, volume, IF gain, drive, bandwidth, compressor, AGC, ANR/DSP/NOTCH and TUNE.
- **Meters:** S‑meter on receive, power and SWR on transmit.
- **FT8:** color‑coded decodes. Tap a decode and the radio runs the whole QSO. Also auto mode, the **All / CQ only** filter, F1–F12 macros, and free text.
- **CW:** decoded text, type‑to‑send through the radio's keyer, F1–F12 macros, and a QSO logger.
- **Logbook:** browse and search the radio's log.
- **Keeps working in your pocket:** stays connected with the screen off, and reconnects by itself after WiFi or cellular drops. If the link drops while you're transmitting, the radio is unkeyed when it reconnects.

---

## What you need

| Item | Requirement |
|---|---|
| Radio software | zBitx **v5.14s or newer** recommended |
| Phone or tablet | Android **8.0 or newer** |
| Network | Same WiFi as the radio, your phone's hotspot, or Tailscale for the internet |
| Your passkey | Set under **Menu → SETUP → PASS KEY** on the radio (case‑sensitive) |

There is currently no iPhone version.

---

## Quick start (home WiFi)

1. **Connect the radio to WiFi** ([WiFi Setup](WiFi-Setup)) and set your **passkey** under **Menu → SETUP**.
2. **Check the web interface works.** On your phone's browser, open `https://zbitx.local:8443`, accept the certificate warning, and log in. If this works, the app will too. **Close the browser tab afterwards** (see *One session at a time* below).
3. **Install the app.** On your phone, open
   **[zBitx-Remote.apk (latest)](https://github.com/drexjj/zbitx-remote/releases/latest/download/zBitx-Remote.apk)**
   and open the downloaded file. The app isn't on the Play Store, so Android will ask you to allow installs from your browser, and Play Protect may warn that it doesn't recognize the app. Choose **Install anyway**.
4. **Allow** the microphone (for SSB) and notification (keeps the connection alive) permissions.
5. **Connect:** tap **Local network** and enter
   - **Radio address:** `zbitx.local` (or the IP from **Menu → WIFI**)
   - **Port:** `8443`
   - **Use TLS:** on
   - **Passkey:** your passkey
   
   Then tap **Connect**.
6. Tap **Set** at the top to check your **callsign and grid**. They're stored on the radio, the same as Menu → SETUP.

---

## Operating away from home

### In the field (phone hotspot)

Your phone makes its own WiFi network and the zBitx joins it. **No internet or cell signal is needed.**

- Set the hotspot's band to **2.4 GHz**. The radio's Pi Zero 2 W can't see 5 GHz networks. (Pixel: *Extend compatibility*. Samsung: *Band → 2.4 GHz*.)
- Join the radio to the hotspot once from **Menu → WIFI** at home. It remembers it after that.
- In the field, connect the app using the IP address shown on the radio's **Menu → WIFI** screen if `zbitx.local` doesn't work. That address can change from one outing to the next.
- Turn Tailscale **off** on the phone while using the hotspot.

### From anywhere (Tailscale)

[Tailscale](https://tailscale.com) creates a private, encrypted link between your phone and the radio. **Don't port‑forward port 8443 on your router.** Use Tailscale instead.

The setup guide includes a script that installs Tailscale on the radio in one step. After that you connect the app with **Tailscale (internet)** and the radio's `100.x.y.z` address. Remote operation uses roughly **2 MB per minute** of data, mostly receive audio.

See sections 9 and 10 of the [setup guide](https://github.com/drexjj/zbitx-remote/blob/main/SETUP_GUIDE.md) for the full steps.

---

## One session at a time

The zBitx allows **one remote session at a time**. The app and the web interface share it. If you log in to the web interface on another device, the app is logged out (and the other way round). The app tells you when this happens. Close other browser sessions, then tap **Reconnect**.

The front panel always works alongside the app.

---

## Tips

- **Phone mic level:** use the app's **Phone mic** slider. The radio's own MIC control doesn't apply to phone audio. **COMP** and the TX EQ still do.
- **Macro files:** the app lists the `.mc` files on the radio (`~/sbitx/web`). CW and FT8 each remember their own choice.
- **Screen‑off drops:** set Android **Settings → Apps → zBitx Remote → Battery** to **Unrestricted**.
- **Updating the app:** download the APK from the same link and install it over the old one. Your settings are kept.

---

## Troubleshooting

| Problem | What to try |
|---|---|
| "Login failed – check the passkey" | The passkey is case‑sensitive. Check it under **Menu → SETUP**. |
| "Connection failed" | Make sure the phone is on the same WiFi as the radio. Try the IP address instead of `zbitx.local`. Port `8443`, TLS on. Confirm the web interface opens in a browser. |
| "Another device logged in" | Close the web interface on other devices, then tap **Reconnect**. |
| Radio can't see the phone's hotspot | Set the hotspot to **2.4 GHz**. |
| Transmit audio quiet or distorted | Adjust **Phone mic**, add a little **COMP**, and hold the phone 5–10 cm from your mouth. |
| "App not installed" when updating | You have a build from before v1.0.3. Uninstall it once, then install the new one. |

More in the [setup guide's troubleshooting section](https://github.com/drexjj/zbitx-remote/blob/main/SETUP_GUIDE.md#12-troubleshooting). Report bugs on the app's [issues page](https://github.com/drexjj/zbitx-remote/issues), and include the version shown under the app's title.

---

## Operate responsibly

**You are the control operator whenever you transmit remotely.** Make sure your license and local rules allow remote operation. Check the frequency, mode and power before transmitting, keep your passkey private, and know how to stop transmitting: release PTT, tap **Stop**, or tap **Disconnect**.

---

*zBitx Remote is based on the sBitx Remote app by VU3UBP, adapted for the zBitx by W9JES and the Radio & Electronics Hub team.*

**Related:** [Voice & Digital Modes »](Voice-and-Digital-Modes) · [TCI & SDR Apps »](TCI-and-SDR-Apps) · [WiFi Setup »](WiFi-Setup)

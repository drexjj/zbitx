# TCI & SDR Apps

*Added in v5.15.*

Starting with v5.15 the zBitx can talk to computer software over your **network**, with no USB cable, no audio loopback, and no separate CAT connection. There are two ways in:

| Interface | Best for | Port |
|---|---|---|
| **TCI** (recommended) | Full control, receive and transmit audio, panadapter I/Q, and CW. Works with **SDR Oxide**, JTDX, WSJT‑X Improved, MSHV and TCI‑aware loggers. | TCP **50001** |
| **HPSDR Protocol 1** | Receive‑only panadapter in classic SDR programs (SparkSDR, SDR Console, Thetis, piHPSDR, linHPSDR). | UDP **1024** |

Both run automatically when the zBitx software starts. You only need the radio's address: `zbitx.local`, or the IP address shown in **Menu → WIFI**.

> The computer running the app must be on the **same network** as the radio (or connected to it over a VPN such as Tailscale).

---

## TCI

TCI (Transceiver Control Interface) is a protocol that carries everything over one network connection: frequency, mode, PTT, drive, volume, RIT, CW speed and text, the S‑meter, **receive audio**, **transmit audio**, and **I/Q** for a panadapter.

- Up to **4 apps** can be connected at once.
- Everything stays in sync. Changes made from the front panel, the web interface or Hamlib CAT show up in every TCI app, and the other way round.

### Recommended: SDR Oxide

We recommend **[SDR Oxide](https://github.com/dividebysandwich/sdroxide)** for TCI. It gives you a full panadapter, waterfall, receive and transmit audio, and keyboard CW in one app. It runs on Windows, macOS and Linux.

**Setting it up:**

1. Install SDR Oxide on your computer from its [GitHub page](https://github.com/dividebysandwich/sdroxide).
2. Make sure the zBitx is on and connected to your network.
3. In SDR Oxide, open **Settings → Radio** and add a radio using the **TCI** interface.
4. Enter the zBitx's address and port: **`zbitx.local`** (or its IP address) and **`50001`**.
5. Set the **sample rate to 48 kHz**. This is the recommended setting for the zBitx: it matches the radio's native TCI rate and gives the most reliable audio and I/Q.
6. Press **Apply / reconnect**. The waterfall should start, and tuning in SDR Oxide moves the zBitx.

**Tuning:** SDR Oxide keeps the panadapter centered and moves your receive frequency within it. Turning the knob on the zBitx, or tuning from the web interface, re‑centers it.

**CW from the keyboard:** SDR Oxide sends keyboard CW as its own keyed tone, and the zBitx transmits it in CW mode. **Set SDR Oxide's CW pitch to the same value as the zBitx's PITCH**, otherwise your signal will be off frequency from where the display shows it.

### JTDX, WSJT‑X Improved and MSHV (digital modes)

With TCI these programs need **no audio cables, virtual audio devices or loopbacks**:

1. **Radio:** choose **TCI Client RX1**. Server: `zbitx.local:50001` (or `<radio-IP>:50001`).
2. **PTT method:** **CAT**.
3. **Audio:** set both the **input** and **output** devices to **TCI audio**.
4. Set the zBitx's mode to **DIGI** (it reports as `digu` over TCI).

> Standard **WSJT‑X** doesn't support TCI. Use **WSJT‑X Improved** or **JTDX**, or connect standard WSJT‑X through Hamlib CAT instead (see [Voice & Digital Modes](Voice-and-Digital-Modes)).

### Loggers and other apps

Any TCI‑aware program can connect to `zbitx.local:50001`. Programs that only speak Hamlib should use the zBitx's Hamlib server on port **4532** (rigctld / "Hamlib NET rigctl").

> **Don't use Hamlib's "TCI" rig backend.** It's unfinished in current Hamlib releases and doesn't work. Connect the program to TCI directly, or use Hamlib NET rigctl on port 4532.

### What TCI can and can't control

| Works over TCI | Notes |
|---|---|
| Frequency, mode | USB, LSB, CW, CWR, AM, DIGI. FT8 mode shows as DIGI. |
| PTT | Transmits the app's audio. In CW, transmits the app's keyed tone, or keys the zBitx's own keyer. |
| Drive | 0–100 |
| Volume / mute | |
| RIT | On/off and offset |
| CW speed and CW text | Text is sent by the zBitx's keyer, in CW or CWR. |
| S‑meter | Not calibrated (S9 is reported as −73 dBm). |
| Receive audio | 48, 24, 12 or 8 kHz. **Use 48 kHz.** |
| I/Q for a panadapter | 48 kHz (default, recommended) or 96 kHz. About 30 kHz of usable span. |

Split, XIT, TUNE and the DSP switches (ANR, NOTCH, etc.) aren't controlled over TCI. Use the front panel or web interface for those.

### Safety notes

- If a TCI app disconnects while transmitting, the radio unkeys.
- If the radio stops transmitting by itself (front panel, timeout), the app is told.
- A transmission started from the front panel, mic PTT or Hamlib is never unkeyed by a TCI app.

---

## HPSDR Protocol 1 (receive‑only panadapter)

Classic SDR programs that speak openHPSDR **Protocol 1** see the zBitx as a single‑receiver **Hermes** radio.

1. Start the zBitx as usual.
2. In the SDR program, choose **Protocol 1 / Hermes** and run **discovery**. The zBitx appears (MAC address `00:1C:C0:A2:22:5B`).
3. Pick a sample rate of **48 kHz** (or 96 kHz). Higher rates are sent as 96 kHz.
4. Tuning in the program tunes the radio.
5. Protocol 1 can't report the zBitx's frequency back to the program. If you want the program to follow the zBitx's knob, also set up its CAT as **Hamlib rigctld** at `zbitx.local:4532`.

**Limits:** receive only (transmit from the program is off by default), one program at a time, and about 30 kHz of usable span because of the radio's crystal filter. While the zBitx transmits, the program receives silence.

---

## Advanced settings

Both servers work out of the box, and most operators never need these settings. To change one, add a `name=value` line to `~/sbitx/data/hw_settings.ini`, for example:

```ini
tci_port=50001
iq_swap=1
```

Put the lines at the **very top of the file**, before any `[section]` header (such as `[tcxo]` or `[tx_band]`), so they're easy to find and can't get mixed up with a section. The settings are read only when the zBitx software starts, so **restart the software or reboot** after editing.

| Setting | Default | What it does |
|---|---|---|
| `tci_port` | `50001` | TCI port. `0` turns TCI off. |
| `tci_bind` | (all) | Listen on one IPv4 address only, e.g. `127.0.0.1` to allow only apps running on the Pi itself. Must be a numeric address, not a name. |
| `hpsdr_enable` | `1` | `0` turns HPSDR Protocol 1 off. |
| `hpsdr_allow_mox` | `0` | `1` lets the SDR program's MOX key the radio (TX audio comes from the loopback; the program's own TX signal isn't used). |
| `hpsdr_iq_gain_db` | `0` | Extra gain on the HPSDR I/Q. |
| `iq_swap` | `0` | `1` swaps I and Q, if signals appear mirrored (a carrier above the dial shows below center). |

> [!WARNING]
> **PA calibration removes these lines.** When **zBitx Autocal** finishes, the radio rewrites `hw_settings.ini` with only its calibration values, and any settings you added here are deleted. The **HW Calibrator** app rewrites the file when it saves too, and may remove them the same way. After calibrating, check the file and add your lines back. See [PA Hardware Calibration](PA-hardware-Calibration).

> Back up `hw_settings.ini` before editing it. It holds your PA calibration. See [Saving Your Configuration Files](Saving-Your-Configuration-Files).

---

## Troubleshooting

| Problem | What to try |
|---|---|
| App can't connect | Check the address and port (`50001` for TCI). Try the IP address from **Menu → WIFI** instead of `zbitx.local`. Make sure the computer is on the same network, and that your computer's firewall allows the app. |
| Connects, but no audio or waterfall | Set the sample rate to **48 kHz**. In JTDX/WSJT‑X Improved, set both audio devices to **TCI audio**. |
| Audio is choppy | Use 48 kHz, and keep the radio close to the WiFi router. A weak WiFi link is the most common cause. |
| CW from SDR Oxide is off frequency | Set SDR Oxide's CW pitch to match the zBitx's **PITCH**. |
| Signals look mirrored in an HPSDR program | Set `iq_swap=1` (see Advanced settings). |
| HPSDR program says the radio is busy | Another HPSDR program is already streaming. Only one at a time is allowed. |
| Hamlib "TCI" rig doesn't work | Expected. Use TCI directly, or Hamlib NET rigctl on port 4532. |

---

**Related:** [Voice & Digital Modes »](Voice-and-Digital-Modes) · [zBitx Remote App »](zBitx-Remote-App) · [WiFi Setup »](WiFi-Setup)

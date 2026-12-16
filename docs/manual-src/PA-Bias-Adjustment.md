# PA Bias Adjustment

This page explains how to set the **bias** of the zBitx power amplifier (PA) transistors. The bias sets how much current the final transistors draw with no signal. Too little gives distorted, splattery SSB. Too much makes the transistors run hot and can destroy them.

**You need to do this:**

- **after replacing the PA (final) transistors**, always, before transmitting at any real power
- if your output is distorted or low even after [power calibration](PA-hardware-Calibration)
- if the PA runs unusually hot when keyed with no audio

When the bias is set, **recalibrate the power output** (see [Step 7](#7-recalibrate-the-power-output)).

> [!CAUTION]
> This procedure means opening the radio and adjusting it while it's powered and transmitting. Work slowly. The safe bias window is small, and turning the trimmer too far can destroy the new transistors within seconds.

---

## Which zBitx do you have?

The zBitx has been made with two different PA designs. **The procedure is the same for both**; only the transistors differ.

| | **zBitx v1** | **zBitx v2** |
|---|---|---|
| Final transistors | 2 × **IRFZ24N** MOSFET, push‑pull | 2 × **AFT05MS004NT1** LDMOS, push‑pull |
| Bias trimmer | **PA_BIAS1** (10 kΩ) | **PA_BIAS1** (10 kΩ) |
| Target bias (both transistors together) | **100–200 mA** above TX idle | **100–200 mA** above TX idle |

If you're not sure which you have, read the part numbers on the two final transistors, or check the model printed on the board or the box.

---

## How the bias circuit works

Understanding this makes the procedure much easier to follow.

- The bias supply is **only switched on while the radio is transmitting**. When you key up, the TX line turns on regulator **U6 (L4941)**, which feeds a **5.6 V zener (D6)** through **R77**.
- The **PA_BIAS1** trimmer takes a portion of that 5.6 V and feeds it to the gates of both final transistors through small resistors (R73/R75 and R74/R741).
- More voltage on the gates means more idle current through the finals.

Because the bias only exists in transmit, **you can only measure and adjust it while the radio is keyed**.

| zBitx v1 (IRFZ24N) | zBitx v2 (AFT05MS004) |
|---|---|
| ![zBitx v1 PA bias circuit](zbias_v1.png) | ![zBitx v2 PA bias circuit](zbias_v2.png) |

*Schematic excerpts from HF Signals' [zBitx](https://github.com/afarhan/zbitx) and [zBitx v2](https://github.com/afarhan/zbitxv2) repositories, © Ashhar Farhan, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

---

## What you need

- **50 Ω dummy load** rated for at least 10 W
- **RF wattmeter** (inline between the radio and the dummy load)
- **Multimeter** that can measure DC current up to 3 A, connected **in series** with the power supply
- **Bench power supply** set to **9.0 V** with the current limit set to about **1.5 A**
- A small **flat‑blade screwdriver or plastic trimmer tool**
- An **ESD wrist strap**. LDMOS transistors in particular are easily damaged by static.

> **Don't run this from the batteries.** Remove the 18650 cells so that all of the radio's current flows through your meter. Don't exceed **9 V**: the zBitx is rated for 6–9 V.

---

## Procedure

### 1. Prepare the radio

1. Disconnect power and **remove the batteries**.
2. Connect **zBitx → wattmeter → dummy load** to the antenna jack.
3. Open the case so you can reach the **PA_BIAS1** trimmer.
4. Turn **PA_BIAS1** to **minimum bias**. On most units that's **fully counter‑clockwise**. You'll confirm the direction in step 4.
5. Connect the multimeter **in series** with the supply's positive lead, set to its DC amps range.
6. Power the radio from the bench supply at **9.0 V** and let the software start.

> [!IMPORTANT]
> **New transistors: start at minimum.** Always turn PA_BIAS1 to minimum *before* the first power‑up with new finals. The trimmer's previous position was set for the old transistors and may be far too high for the new ones.

### 2. Set up the radio so nothing is transmitted

On the front panel (or web interface):

| Setting | Value |
|---|---|
| Frequency | **7.035 MHz** |
| Mode | **USB** |
| **DRIVE** | **0** |
| **MIC** | **0** |

With DRIVE and MIC at 0 and no audio, the PA has no signal to amplify. The only current that changes when you adjust PA_BIAS1 is the bias current.

### 3. Measure the TX idle current

1. **Key the transmitter**: tap **TX** on the front panel, or use your PTT. **Don't speak into the microphone**, and don't use TUNE (it sends a carrier).
2. Read the supply current on the multimeter and **write it down**. This is your **TX idle current**, with zero bias on the finals. It includes the Raspberry Pi, the display and the driver stage.
3. Unkey.

### 4. Raise the bias

1. Key the transmitter again.
2. Turn **PA_BIAS1** **very slowly**, a small fraction of a turn at a time, in the direction that **increases** the current. If the current doesn't move after a little rotation, you may be turning the wrong way. Return to the start and try the other direction.
3. Watch the meter. Stop when the current is **100–200 mA above** the idle current from step 3. Aim for the middle, about **150 mA above idle**.

   **Example:** idle reading 0.62 A → set the bias so the meter reads about **0.77 A** (anywhere from 0.72 to 0.82 A is fine).

4. Unkey.

> [!WARNING]
> **Never let the bias go more than 200 mA above idle.** The current rises steeply near the top of the trimmer's range. If the reading jumps or keeps climbing on its own, unkey immediately and turn the trimmer back towards minimum.

### 5. Check that it's stable

1. Let the radio sit in receive for 30 seconds or so.
2. Key the transmitter again (DRIVE still 0, no audio) and hold for **30 seconds** while watching the meter.
   - The reading should settle and stay **100–200 mA above idle**.
   - **If it keeps creeping up** as the transistors warm, the bias is too high. Turn it down a little and test again.
   - **If it's below 100 mA above idle**, turn it up slightly.
3. Carefully feel the area around the final transistors. It should be **warm, not hot**. On the **v1**, use a cooling fan, as you would for [power calibration](PA-hardware-Calibration).
4. Unkey.

### 6. Test with RF

1. Set **DRIVE** to about **20** and send a short **TUNE** carrier, or a few seconds of CW, into the dummy load.
2. Check the wattmeter shows output, and that the supply current goes up smoothly as you raise DRIVE.
3. Increase DRIVE step by step. The zBitx is a **5 W** radio. Stop at around 5 W, even if the radio can give more on some bands.
4. If you have a second receiver nearby, listen to your SSB audio for distortion.

If output is very low, or the radio draws heavy current with little output, recheck the transistor soldering and orientation before going further.

### 7. Recalibrate the power output

New transistors don't have exactly the same gain as the old ones, so the per‑band power settings need redoing.

1. Close the case and **refit the batteries** if you use them.
2. Run **[PA Hardware Calibration](PA-hardware-Calibration)**. **zBitx Autocal** is the easiest option. Follow the warning on that page about backing up `hw_settings.ini` before you start.
3. Compare your results with the **Typical Output Power** table on that page.

---

## Replacing the PA transistors: summary

1. Back up your files, especially `hw_settings.ini` ([Saving Your Configuration Files](Saving-Your-Configuration-Files)).
2. Replace **both** final transistors with the **same part number** as your model: IRFZ24N (v1) or AFT05MS004NT1 (v2). Use matched parts from the same batch if you can.
3. Turn **PA_BIAS1 to minimum** before powering up.
4. Set the bias using this page.
5. Recalibrate the power output ([PA Hardware Calibration](PA-hardware-Calibration)).

---

## Troubleshooting

| Symptom | Likely cause / what to try |
|---|---|
| Current doesn't change at all when turning PA_BIAS1 | You're not transmitting (bias only exists in TX), you're turning the wrong way, or a final transistor isn't connected. Check the gate resistors and solder joints. |
| Current jumps by far more than 200 mA | Unkey at once and turn to minimum. Check for a shorted transistor or a solder bridge before trying again. |
| Bias creeps upward while keyed | Bias too high, or poor cooling. Turn it down, and on the v1 make sure a fan is blowing on the PA. |
| Plenty of current but little RF output | A final mounted or soldered wrongly, or a problem in the output transformer or low‑pass filters. |
| Output fine but SSB sounds distorted | Bias too low. Bring it towards the middle of the window (about +150 mA). |

---

**Related:** [PA Hardware Calibration »](PA-hardware-Calibration) · [Saving Your Configuration Files »](Saving-Your-Configuration-Files) · [V1 Tombstone and Shield Mod »](Tombstone-and-Shield-Mod)

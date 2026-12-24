# AARNA v8 SMD | direct-cell prototype

Open [the SMD project](AARNA-v8-SMD/AARNA-v8-SMD.eprj3). The older Battery project uses a boost circuit and two wires. Its assembly instructions do not apply here.

## Power

BT1 positive connects through removable JP1 to VCC3, the 3V3 pin of U1. BT1 negative connects to GND. C1 (2200 uF, 6.3 V, polarized, pad 1 positive) and C2 (100 nF) bypass this rail. U1 pin 1 (5 V) is unused. There is no regulation, reverse-cell protection, charge protection or automatic source switching on the carrier.

**Open JP1 and remove the cell before connecting USB.** Never connect a primary cell to a live or precharged rail. Unplug USB and discharge C1 through a resistor before reconnecting the cell. Use a tool-secured battery cover. See [Energizer CR2032](https://energizer.com/wp-content/uploads/2024/09/cr2032.pdf).

The [ESP32-H2 recommended range](https://documentation.espressif.com/esp32-h2_datasheet_en.pdf) starts at 3.0 V. The nominal cell voltage is already at this limit. C1 reduces brief voltage dips but cannot restore a depleted cell voltage. With a 100 mA net discharge, 2200 uF drops about 45 mV per millisecond before ESR losses. Test with a current-limited cell simulator first. Check capacitor inrush and leakage, backfeed through the onboard regulator, cold startup, commissioning and radio bursts at U1. No battery life or reliable operation is established.

## Rev E assembly

Mount the headerless [Waveshare ESP32-H2-Zero](https://docs.waveshare.com/ESP32-H2-Zero) on the front with USB-C at the top. Provide enclosure access for RST and BOOT and a window for the onboard RGB LED. GPIO8 and GPIO9 stay on the module. SW1 through SW6 retain the original firmware mapping. Check LED current and brightness under load.

The front and rear GND regions are stitched together. Preserve the antenna opening on both layers from x 16 to 28 mm and y 18.7 to 29 mm measured from the upper left in front view. Test radio range in the enclosure. Earlier SMD-front.png and SMD-back.png show Rev B only.

All carrier lands are SMD. Match the selected parts to the provisional footprints before ordering, especially BT1 (two isolated terminals on 28 mm centers), and JP1 (removable link on 2.54 mm centers). Confirm capacitor height, polarity, ESR and leakage. Run verify_smd.py for the SMD variant.

Button row centers are 34, 56 and 78 mm down from the top edge, 2 mm lower than Rev C. Board dimensions remain 44 x 96 mm.

C1 uses [Vishay 592D228X06R3X2T20H](https://www.vishay.com/docs/40004/592d.pdf), case X, 2 mm maximum height. Its two 3 x 7.9 mm lands have a 9.2 mm gap. C1 is on the rear above BT1. With USB up, the positive pad is on the left when viewed from the rear. Check leakage at operating voltage and inrush before relying on battery life. C2 is a 100 nF 0603 ceramic, X7R 10 V, near 3V3. Verify the required bulk capacitance under actual radio loads.

SW1 through SW6 use [Omron B3S-1000](https://omronfs.omron.com/en_US/ecb/products/pdf/en-b3s.pdf), 6 x 6.6 mm, 4.3 mm nominal height. The footprint rotates the data sheet top view clockwise 90 degrees. The two left lands correspond to terminals 1 and 2 (GPIO), the right lands to 3 and 4 (ground). EasyEDA uses two logical pins with two physical lands each. Check plunger clearance and C1 clearance during cell replacement.

## Historical Rev D assembled previews

[Front](SMD-RevD-assembled-front.png) and [back](SMD-RevD-assembled-back.png) were exported from EasyEDA Pro. The 11 placements and installed cell use simplified board-level 3D bodies. These are fixed in position and do not move with footprints. Update assembly_preview.py coordinates if the layout changes and regenerate with the project closed. Confirm actual part dimensions and enclosure fit before manufacture.

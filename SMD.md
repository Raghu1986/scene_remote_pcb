# AARNA v8 SMD | direct-cell prototype

Open [the SMD project](AARNA-v8-SMD/AARNA-v8-SMD.eprj3). The older Battery project uses a boost circuit and two wires. Its assembly instructions do not apply here.

## Power

BT1 positive connects through SW7 pins 1 and 2 to VCC3, the 3V3 pin of U1. BT1 negative connects to GND. C1 (2200 uF, 6.3 V, polarized, pad 1 positive) and C2 (100 nF) bypass this rail. U1 pin 1 (5 V) is unused. There is no regulation, reverse-cell protection, charge protection or automatic source switching on the carrier.

**Set SW7 to OFF and remove the cell before connecting USB.** Never connect a primary cell to a live or precharged rail. Unplug USB and discharge C1 through a resistor before reconnecting the cell. Use a tool-secured battery cover. See [Energizer CR2032](https://energizer.com/wp-content/uploads/2024/09/cr2032.pdf).

The [ESP32-H2 recommended range](https://documentation.espressif.com/esp32-h2_datasheet_en.pdf) starts at 3.0 V. The nominal cell voltage is already at this limit. C1 reduces brief voltage dips but cannot restore a depleted cell voltage. With a 100 mA net discharge, 2200 uF drops about 45 mV per millisecond before ESR losses. Test with a current-limited cell simulator first. Check capacitor inrush and leakage, backfeed through the onboard regulator, cold startup, commissioning and radio bursts at U1. No battery life or reliable operation is established.

## Rev H assembly

Mount the headerless [Waveshare ESP32-H2-Zero](https://docs.waveshare.com/ESP32-H2-Zero) on the front with USB-C at the top. Provide enclosure access for RST and BOOT and a window for the onboard RGB LED. GPIO8 and GPIO9 stay on the module. SW1 through SW6 retain the original firmware mapping. Check LED current and brightness under load.

The front and rear GND regions are stitched together. Preserve the antenna opening on both layers from x 16 to 28 mm and y 18.7 to 29 mm measured from the upper left in front view. Test radio range in the enclosure. Earlier SMD-front.png and SMD-back.png show Rev B only.

BT1 uses the [Robu CR2032 BS-8](https://robu.in/product/cr2032-bs-8-button-battery-patch-holder-golden-foot/) on the rear. The provisional [EasyEDA C9900110766 footprint](https://easyeda.com/api/products/C9900110766/components?version=6.4.19.5) has 21.175 mm between contacts. With USB up in rear view, the left land (3.05 x 3.40 mm) is positive and the right (4.50 x 2.40 mm) is negative. The project retains pin 1 positive and pin 2 negative, opposite the source numbering. Before ordering boards, compare a sample to a 1:1 rear print and verify continuity from the side clip to positive and the base spring to negative with the holder empty. Fit the cell positive face outward. Check terminal polarity with a meter before installing the cell.

SW7 is the [C&K JS102011SAQN](https://robu.in/product/js102011saqn-ck-300ma-surface-mount-spdt-6v-5-thousand-times-smd-slide-switches-rohs/) on the front at the lower edge. Keep three 1.20 x 2.50 mm pads on 2.50 mm pitch. Provide a case opening for the 2 mm slide travel. Two 0.9 mm unplated locating holes are 6.8 mm apart. Viewed from the front with USB up, left connects CELL to VCC3 and right selects unused pin 3. OFF disconnects only the cell. Confirm switch continuity and drill fit on a sample before production.

Button row centers are 34, 56 and 78 mm down from the top edge, 2 mm lower than Rev C. Board dimensions remain 44 x 96 mm.

C1 uses [Panasonic EEEFT0J222AP](https://industrial.panasonic.com/ww/products/pt/aluminum-cap-smd/models/EEEFT0J222AP), 2200 uF 6.3 V aluminum electrolytic, [element14 India 2065958](https://in.element14.com/panasonic/eeeft0j222ap/cap-alu-elec-2200uf-6-3vdc-smd/dp/2065958). Allow clearance above the 10.2 mm can on the rear, up from 2 mm on Rev E. The two 4.1 x 2 mm lands have a 4.6 mm gap. The stripe marks negative. C1 is on the rear above BT1. With USB up, the positive pad is on the left when viewed from the rear. Check leakage at operating voltage and inrush before relying on battery life. C2 is [Murata GCJ188R72A104KA01D](https://robu.in/product/gcj188r72a104ka01d-murata-cap-ceramic-0-1uf-100v-x7r-10-pad-smd-0603-soft-termination-125c-t-r-automotive-aec-q200/), 100 nF 0603 X7R 100 V, near 3V3. The [Murata reflow pattern](https://search.murata.co.jp/Ceramy/image/img/A01X/G101/ENG/GCJ188R72A104KA01-02B.pdf#page=26) uses 0.70 x 0.80 mm pads with a 0.80 mm gap. Verify the required bulk capacitance under actual radio loads.

SW1 through SW6 use [Shou Han TS6645TPFS-HT 350GF 072](https://robu.in/product/ts6645tpfs-ht-350gf-072-shou-han-50ma-6mm-100m%cf%89-100000-times-12v-350gf-6mm-4-5mm-round-button-standing-paste-spst-smd-4p6x6mm-tactile-switches-rohs/), 6 x 6 mm, 4.5 mm high. The [EasyEDA C2858281 land pattern](https://easyeda.com/api/products/C2858281/components?version=6.4.19.5) is rotated 90 degrees counterclockwise in front view. Each pad is 1.5 x 2.3 mm with 4.5 mm horizontal and 9.1 mm vertical center spacing. The two left lands correspond to terminals 1 and 2 (GPIO), the right lands to 3 and 4 (ground). EasyEDA uses two logical pins with two physical lands each. Check plunger clearance and C1 clearance during cell replacement.

## Historical Rev D assembled previews

[Front](SMD-RevD-assembled-front.png) and [back](SMD-RevD-assembled-back.png) were exported from EasyEDA Pro. The 11 placements and installed cell use simplified board-level 3D bodies. These are fixed in position and do not move with footprints. Update assembly_preview.py coordinates if the layout changes and regenerate with the project closed. Confirm actual part dimensions and enclosure fit before manufacture.

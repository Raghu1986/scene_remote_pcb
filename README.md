# AARNA Scene Remote v8

**Current revision** [AARNA-v8-SMD](AARNA-v8-SMD/AARNA-v8-SMD.eprj3) uses direct CR2032 power and a front-mounted H2-Zero with onboard controls. Read [SMD assembly and power limits](SMD.md) before use.

## Earlier wired revision

Open [AARNA-v8-Battery](AARNA-v8-Battery/AARNA-v8-Battery.eprj3) for the CR2032 prototype. Keep its pcb and sch subfolders with the project. The separate AARNA-v8 folder preserves the earlier USB design.

## Front status and rear reset

Before mounting the Zero, run two short insulated wires from its underside pads to J1. Allow space under the board for the wires. J1 is a pair of solder holes. Never bridge them with a shunt.

| Rear connection | Module pad | Function |
|---|---|---|
| J1.1, IO9 | GPIO9 / BOOT | SW7 shorts this input to ground when pressed |
| J1.2, IO8 | GPIO8 / LOG | D2 receives the same data as the onboard RGB LED |

D2 is a [Worldsemi WS2812B V5](https://datasheet.lcsc.com/lcsc/2006151006_Worldsemi-WS2812B-B-W_C114586.pdf) in a 5050 package centered at X 22 mm, Y 10.5 mm from the top left of the front. Align pin 1 with the 1 mark. DOUT is intentionally open. C2 is a 100 nF 0805 ceramic bypass capacitor across SYS5 and ground. Check the exact LED revision, supply and logic levels, and measure its idle and active current on the CR2032 prototype.

SW7 is a normally open two-pin tactile switch on the rear, 5.08 mm lead pitch, centered 12 mm from the right and 10 mm from the bottom as viewed from the rear. With Breeze v8 running, holding SW7 for five seconds clears pairing. Keep it released during power-up. Use the Zero's RST switch for a hardware restart. No firmware change is required.

After routing GPIO14 around J1, EasyEDA Pro 4.1.128 reported no PCB issues and no schematic errors or warnings. The separate wire links between J1 and the Zero must be verified by continuity testing.

## Battery prototype

The reference image determines the rear cell position. The circuit is an experimental design. The tall front components need enclosure clearance and may require an enclosure redesign.

| Ref | Proposed part | Connection |
|---|---|---|
| BT1 | Keystone 103 style CR2032 holder, 20.49 mm pitch | Rear, pad 1 positive, pad 2 ground |
| R1 | 22 ohm pulse-rated axial, 10.16 mm pitch | Limits initial reservoir current, does not impose a hard current limit |
| C1 | 2200 uF low leakage, 6.3 V or higher, 5 mm pitch, 10 mm diameter maximum | Pad 1 positive STORE, pad 2 ground |
| JP1 | 2.54 mm removable shunt | Connects STORE to VIN |
| U2 | [Pololu U1V10F5](https://www.pololu.com/product/2564) boost module | VIN, GND, OUT in front view. Check physical orientation before soldering |
| D1 | 1N4001 axial | Anode to boost output, band to SYS5 at the K mark, feeding U1 pin 1 |

**Remove JP1 before connecting USB.** Never charge the primary cell. The diode is intended to block current into the converter. It cannot isolate USB VBUS from U1. There is no automatic source selection or reverse-cell protection. Use a tool-secured battery cover and keep loose cells away from children. See [Energizer CR2032 data](https://energizer.com/wp-content/uploads/2024/09/cr2032.pdf).

## Test before assembly or production

1. Verify the holder polarity, module pin order, diode band, C1 polarity, antenna clearance and case fit with actual parts. Keep solder tails clear of the battery and use an insulated holder base.
2. Start with USB disconnected, JP1 open and a current-limited cell simulator in place of BT1. Check STORE precharge before fitting JP1. Confirm boost startup and measure SYS5 and U1 3V3 under load. Check USB connector backfeed before any host connection.
3. Scope cold boot, Thread join, commissioning, repeated taps and idle wake with realistic fresh and depleted cell impedance. Verify safe cell current and startup margin. At 100 mA net reservoir discharge, 2200 uF loses about 0.45 V in 10 ms. Sustained radio activity may brown out the remote. Measure converter idle current and capacitor leakage before estimating battery life.
4. Open JP1 before USB tests. Check reverse leakage and discharge C1 through a resistor before replacing a cell. Do not use a primary cell until electrical limits have been validated.

EasyEDA Pro 4.1.128 checked the battery project from this checkout. PCB DRC reported no issues across 126 checks. Schematic DRC reported zero fatal errors, errors and warnings. Run python verify_pinout.py to check the GPIO and battery pad assignments. The DRC checks do not validate runtime, power delivery or physical fit.

## Front view

| Row | Left | Right |
| --- | --- | --- |
| Top | SW1 / GPIO10 | SW2 / GPIO11 |
| Middle | SW3 / GPIO12 | SW4 / GPIO13 |
| Bottom | SW5 / GPIO14 | SW6 / GPIO0 |

Each momentary switch closes to ground. The Breeze v8 sketch enables internal pull-ups. USB faces the top edge. The module mounts on the back.

## Before fabrication

- Confirm 44 by 96 mm outline, 3.2 mm holes on 4 mm offsets and button centers at X 12/32 mm and Y 32/54/76 mm against the enclosure.
- Verify the rear header mirror, pin numbering, 15.24 mm row spacing, USB overhang and antenna clearance against the physical board and [Waveshare schematic](https://files.waveshare.com/wiki/ESP32-H2-Zero/ESP32-H2-Zero-Schematic.pdf).
- Select actual switches. The provisional 5.08 mm two-pin through-hole pattern differs from the four-terminal switches in the reference.
- Verify D2 alignment with the light pipe and SW7 clearance at the rear opening.
- Run EasyEDA ERC and DRC, inspect the nets and print a 1:1 fit check before ordering.

## Legacy files (pre-conversion only)

The legacy folder holds the original conversion inputs. They predate the module rotation correction and schematic synchronization. Never fabricate from these files. SceneRemote.esch and SceneRemote.epcb are text snapshots. They do not update with editor changes. The Python scripts use the bundled EasyEDA Pro Quick Start database schema. Run build.py only in a clean folder. Run check.py alongside the original eprj for schematic endpoint, projected pad connectivity and basic spacing checks. These checks assume rear X mirroring and do not replace editor verification.


## U1 edge map

Look directly at the mounted module on the rear with USB-C at the top. The front PCB view swaps the columns. Numbers are carrier footprint pad identifiers.

| Left pad | Left signal | Right signal | Right pad |
|---:|---|---|---:|
|1|5V|GPIO24 / TX|18|
|2|GND|GPIO23 / RX|17|
|3|3V3|GPIO25|16|
|4|GPIO0 / SW6|GPIO22|15|
|5|GPIO1|GPIO14 / SW5|14|
|6|GPIO2|GPIO13 / SW4|13|
|7|GPIO3|GPIO12 / SW3|12|
|8|GPIO4|GPIO11 / SW2|11|
|9|GPIO5|GPIO10 / SW1|10|

The module underside has GPIO27 (USB D+), GPIO26 (USB D-), GPIO9 (BOOT) and GPIO8 (LOG). Only GPIO9 and GPIO8 connect to J1 via short insulated wires. Leave the USB test pads alone. The schematic groups pins by function. Run python verify_pinout.py to check the saved project against the supplied pinout.




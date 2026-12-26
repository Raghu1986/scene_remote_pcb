# AARNA Rev J printable remote

![Front, rear and magnetic cover](preview.png)

Print **one of each of the ten files** in [stl](stl/). Dimensions are in mm. The closed case measures 50 x 102 x 30.2 including the 3.2 magnetic plate. The PCB is unchanged. Prototype only, pending a physical fit check.

## Buy or measure first

| Quantity | Hardware | Fit |
|---|---|---|
| 8 | Axially magnetized 6 x 2 mm disc magnets | Four pairs in 6.34 diameter x 2.20 deep pockets. Use a compatible two-part epoxy. |
| 4 | M2.5 x 20 mm thread-forming screws for plastic | Pan head up to 5.0 diameter x 2.5 high. Front bosses have 2.10 pilots. |
| 2 | M2 x 5 mm thread-forming screws for plastic | Low heads up to 4.0 diameter x 1.2 high. Door bosses have 1.66 pilots. |

Screw lengths exclude heads. Measure pilots and try the selected threads in scrap first. Use hand torque. The blind holes must not be pierced. Check the magnetic pairs attract through their recesses before bonding. Keep loose magnets and coin cells away from children. Bond the magnets permanently and seal the exposed faces with epoxy flush or slightly below the plastic. Reject loose inserts. The independent battery door must stay fastened with both screws even under the magnetic plate. This is not a certified child-resistant enclosure. See [CPSC coin cell guidance](https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Button-Cell-Coin-Battery-Information-Center).

## Print

- Start with PETG, 0.4 mm nozzle, 0.16 or 0.20 mm layers, four walls, five top and bottom layers and 25% infill. Import in mm at 100%. Use a smooth bed, calibrated first layer and elephant-foot compensation. Keep brims outside mating edges.
- Files are oriented for the bed. Front and keys print face down. Keep the engraved surfaces clear. The key flanges overhang about 0.73 mm. Test key 1 before printing the rest. Add local supports under the small roof of the SW7 cutout if needed.
- Rear shell prints exterior down with posts up. Use removable build-plate supports under the recessed hatch seat and inspect bridges across counterbores and magnet sockets in the slicer. Clear all recesses before fitting. The battery door prints outer face down. The magnetic plate prints flat exterior down with pockets up.
- Key operating clearance is 0.30 per side. Deburr without removing the retaining flange. Use optional paint fill for the 0.4 deep digits and logo. Filament shrinkage, screw fit and the fit of moving parts need testing.

## Assembly

1. Dry fit without a cell. Check the soldered module, USB overhang, actual cap height, slider and LED against the printed shell. There is no exterior USB opening. Program before closing the case. Follow [battery isolation and SW7 current limits](../SMD.md).
2. Lay the front face down, indicator end up. Insert keys face down from inside. Looking into the shell, place **2 1 / 4 3 / 6 5** from top to bottom. The circular pushers face you. Keep flat until the PCB captures them.
3. Lower the PCB switches down, USB at the indicator end. Guide SW7 into the bottom notch. The USB plug shell fits a blind pocket. The four PCB holes should align freely. The two service holes and center LED aperture follow the project's approximate module model. Verify alignment before probing with an insulated tool.
4. Fit the rear shell over the PCB. Screw through the four counterbores and PCB holes into the front posts in a cross pattern. Check for warp, rattles and free return on all six keys. The nominal gap to the 4.5 mm switch is 0.18. If necessary adjust the pusher endpoint in build.py and reprint the keys. The small slider is recessed and may need a fingernail or blunt plastic tool.
5. Verify the holder and polarity before installing the coin cell, positive face outward. The rounded rectangular door provides room for the holder clips. If access is tight, remove the rear shell instead of prying against the PCB. Secure the door with both short screws.
6. Match the cover orientation and mark polarity in pairs. The magnet rows are 17 and 87 mm from the top. Bond and fully cure the magnets away from the electronics before final assembly. Fit the smooth cover. Lift it at the bottom finger recess. Check retention, switch operation and radio range with the cover fitted.

## Model checks

The generator reads the EasyEDA board outline, component centers and four 3.2 mm holes from the repository. Coordinates start at the PCB upper left as seen from the front. Mount centers are x 4/40 and y 4/92. Button centers are x 12/32 and y 34/56/78. PCB thickness is assumed 1.6. The front surface is 9 mm ahead of the PCB. C1 has about 0.86 mm nominal clearance to the rear wall. Verify the actual installed height including solder before closing.

Run python enclosure/build.py from the repository using Python 3.11, manifold3d 4.0.0 and numpy 2.4.6. It regenerates the STLs, tests for interference between solids, simplified component envelopes and magnet seats, checks 0.5 mm key motion against front plastic, and checks that each serialized mesh is one closed solid with paired directed edges. These checks do not measure actual switch travel, component tolerances, antenna performance or mechanical strength.

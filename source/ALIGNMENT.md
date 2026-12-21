# How the 1940 map was lined up

The first version placed each scanned sheet as a plain rectangle, which made the sheets about 10-15% too wide and ignored a tilt of about 3 degrees. The error grew toward the west and south, to more than 1 km.

This version fits each sheet to landmarks that are drawn on Steinberg's maps and still exist (positions from OpenStreetMap), using a smooth second-order curve fit. The sheets are also joined to each other where their edges meet.

| Sheet | Landmark | Average error before | Average error now | Largest now |
|---|---|---|---|---|
| 1 north | Hillsboro Canal | 505 m | 41 m | 173 m |
| 1 north | Coast | 53-95 m | 33-38 m | 107 m |
| 2 central | North New River Canal | 1,018 m | 26 m | 43 m |
| 2 central | New River and its forks | 85-393 m | 25-26 m | 60 m |
| 2 central | Middle River | 144 m | 24 m | 80 m |
| 2 central | Coast | 59 m | 27 m | 108 m |
| 3 south | South New River Canal | 838 m | 50 m | 132 m |
| 3 south | Dania Cut-off Canal | 410 m | 32 m | 85 m |
| 3 south | Broward/Miami-Dade line | 1,358 m | 28 m | 79 m |
| 3 south | Coast | 239 m | 17 m | 35 m |

These are errors to the nearest point on each landmark used in the fit, so real errors between landmarks can be larger. One bend of the Hillsboro Canal is still about 210 m off.

Checks not used in the fit:
- Pine Island Ridge Natural Area: 55% of today's park is on mapped hammock and 99% is within 100 m of it.
- Printed township lines agree to about 60 m on the central sheet, and 300-450 m at the north sheet's far west edge.

## Shapes removed
- 87 border lines, titles and pieces of ocean lettering (40 north, 20 central, 27 south).
- 7 river and lake names that had been traced as mangrove, hammock or strand.
- The strip between the banks of the South New River Canal, which had been read as hammock (the diagonal line across Cooper City).
- 20 place names and specks inside the Everglades marsh, turned back into marsh.

## Shapes added from the scans
- Pine Island Ridge, labelled low hammock (LH) on sheets 2 and 3. The earlier tracing had missed nearly all of it.
- "Pine Island Ridge - western portion", from the inset on sheet 3 (Long Key). Placed using the inset's printed range line (R.40/R.41) and its canal.
- Narrow strips along the sheet edges that the earlier tracing had cropped off, and the Everglades marsh south of the North New River Canal on sheet 2.

## Still not fixed
- Some small patches inside the sheets were never given a type in the original tracing. They fall back to the 1967 map.
- A few patches may carry a neighbor's label.

`data/alignment1940.json` holds the fitted numbers for each sheet.

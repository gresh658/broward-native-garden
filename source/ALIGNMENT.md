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

# How the 1943 map was lined up

The 1943 outlines come from the "Broward ecosystems 1940 and 1943" artifact, traced from Davis (1943), figure 71, drawn at 1:400,000. The artifact placed the scan as a plain rectangle. This version bends it smoothly (a thin-plate spline) so its canals, coast and county lines land on today's positions from OpenStreetMap.

| Landmark | Average error before | Average error now | Largest now |
|---|---|---|---|
| North New River Canal | 224 m | 50 m | 158 m |
| South New River Canal | 279 m | 33 m | 159 m |
| Miami Canal | 458 m | 49 m | 338 m |
| Hillsboro Canal | 235 m | 112 m | 575 m |
| Dania Cut-off Canal | 203 m | 118 m | 625 m |
| County line (north, west, south) | 149-331 m | 19-44 m | 323 m |
| Coast | 217 m | 46 m | 163 m |

The canal and coast numbers are distances to the nearest point on each line, so they understate the error along the line. At 15 exact points (canal bends, junctions and county corners), the average error went from 639 m to about 80 m.

Checks:
- Hiding each of the 15 points in turn and predicting it from the rest gives an average error of about 340 m, and up to about 870 m. That is the better guide to accuracy between landmarks.
- Cypress Creek's mouth, not used in the fit, did not improve: 647 m before, 790 m now.
- Where the 1943 and 1940 maps overlap, they name the same community at only about 27% of spots, before and after. Davis often drew pine flatwoods or wet prairie where Steinberg mapped something else. The app uses 1940 wherever it exists.

Other changes to the outlines:
- Overlapping zones were cut so each spot has one answer.
- Zones were trimmed to where the 1940 map has nothing (tucked about 20 m under its edges), so the 1943 colors don't show through the 1940 ones.
- Outlines that ended at the county line were extended to today's county line. One 3 sq km corner of Parkland was filled in as slough, which is what the scan shows there.
- Specks smaller than about 0.05 acre were dropped.

`data/alignment1943.json` holds the fitted numbers.

# Decision note - Hillside terrain review (synthetic training data)

**Data are synthetic.** The 7 x 7 elevation grid is not a real place and must not be used for real safety, access, construction or land-management decisions.

## 1. Raster inspection (`data/hillside_inspection_dem.asc`)
| Property | Value |
|---|---|
| Rows x columns | 7 x 7 (49 cells), 1 band |
| Cell size | 30 m x 30 m (metres) |
| Extent | X 330000-330210, Y 5750000-5750210 |
| CRS / coordinate units | EPSG:32612, WGS 84 / UTM zone 12N; metres. The .asc has no CRS of its own, so it was assigned (not reprojected). The project CRS is also EPSG:32612. |
| Elevation range | minimum 210 m (north-west corner), maximum 300 m (south-east corner) |
| NoData | -9999; no input cell uses it |
| Suitable for terrain analysis? | Yes: one band of elevation in metres on a regular grid with metre cell size, so slope and aspect are valid with Z factor 1. It is very small, so it only supports a coarse pattern. |

## 2. Settings used
- **Slope:** GDAL Slope, input `hillside_inspection_dem`, Band 1, Z factor 1, output in degrees, Compute edges unchecked -> `outputs/slope_degrees.tif`.
- **Aspect:** GDAL Aspect, same input and band, defaults (0-360 degrees, 0 = north) -> `outputs/aspect_degrees.tif`.

## 3. Validation
- Slope values are 5.6 to 32.3 degrees: non-negative and below 90, so they are degrees, not percent.
- Aspect values are 286 to 331 degrees: compass directions, not elevations.
- Both outputs are 7 x 7 with 30 m cells in EPSG:32612. The outer ring of cells (24 of 49) is NoData (-9999) because slope and aspect need all eight neighbours and edges were not computed; 25 interior cells have values.

## 4. What the analysis shows
Cells are numbered by row (1 = north) and column (1 = west).
- **Steepest:** the central-to-east part, about 30-32 degrees, peaking at row 3, column 5 (32.3 degrees), with similar values in rows 3-6, columns 3-5.
- **Gentlest:** the north-west interior, from row 2, column 2 (5.6 degrees) up to about 17 degrees across rows 2-5 in columns 2-3.
- **Direction:** slopes face mainly north-west (286-331 degrees). They face more northerly (about 320-331 degrees) in the north-east of the grid, and more westerly (about 286-295 degrees) in the south-west.

## 5. What the parks team could reasonably do next
Use the pattern to plan where to look first during a real field inspection: compare the steep central-east band with the gentler north-west side, and check aspect for sun, snow and drainage questions on a real DEM.

## 6. What must not be concluded from this raster alone
That any route is safe, accessible, stable or buildable; that the ground conditions (soil, vegetation, water, hazards) are known; or anything about a real place. Slope and aspect from a 30 m, 7 x 7 synthetic grid do not capture small features, and the edge cells have no values at all.

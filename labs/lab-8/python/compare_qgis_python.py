"""Compare the QGIS building-district pairs with the Python (GeoPandas) pairs, by building ID.

Run from the lab-8 folder after python/building_district_join.py:
    python python/compare_qgis_python.py
"""
from pathlib import Path
import pandas as pd
import geopandas as gpd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "output"

def pairs_qgis(name):
    g = gpd.read_file(OUT / f"{name}.gpkg")
    return {(r.building_id, None if pd.isna(r.district_id) else r.district_id) for r in g.itertuples()}, len(g)

def pairs_python(name):
    t = pd.read_csv(OUT / f"{name}.csv")
    return {(r.building_id, None if pd.isna(r.district_id) else r.district_id) for r in t.itertuples()}, len(t)

lines = []
rows = []
for label, q, p in (("within", "buildings_within_districts", "python_within"),
                    ("intersects", "buildings_intersects_districts", "python_intersects")):
    qs, qn = pairs_qgis(q)
    ps, pn = pairs_python(p)
    only_q, only_p = sorted(qs - ps, key=str), sorted(ps - qs, key=str)
    matched = {b for b, d in qs if d is not None}
    counts = pd.Series([b for b, d in qs if d is not None]).value_counts()
    lines.append(f"{label}: QGIS rows={qn}, Python rows={pn}; pairs identical={qs == ps}; only in QGIS={only_q}; only in Python={only_p}")
    lines.append(f"{label}: distinct buildings QGIS={len({b for b, _ in qs})}, Python={len({b for b, _ in ps})}; "
                 f"unmatched={sorted(b for b, d in qs if d is None)}; multiple matches={sorted(counts[counts > 1].index)}")
    for b, d in sorted(qs | ps, key=str):
        rows.append({"predicate": label, "building_id": b, "district_id": d, "in_qgis": (b, d) in qs, "in_python": (b, d) in ps})
pd.DataFrame(rows).to_csv(OUT / "qgis_python_pair_comparison.csv", index=False)
(OUT / "qgis_python_comparison.txt").write_text("\n".join(lines) + "\n")
print("\n".join(lines))

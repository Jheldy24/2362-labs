# QGIS 3.44 Python Console script for Lab 8 (run with: exec(open(r"<path>\qgis_console_script.py").read()))
import os, processing
from qgis.core import QgsProject, QgsVectorLayer, QgsLayoutExporter, Qgis
from qgis.utils import iface

BASE = r"C:\Users\kiara\RDP-Fall-2026\AIDA_2362_Kiara\labs\lab-8"
IN, OUT = os.path.join(BASE, "data", "input"), os.path.join(BASE, "data", "output")
log = []
for d in (OUT, os.path.join(BASE, 'maps'), os.path.join(BASE, 'documentation')): os.makedirs(d, exist_ok=True)
def p(name): return os.path.join(OUT, name + ".gpkg")
def gpkg(name): return QgsVectorLayer(p(name) + "|layername=" + name, name, "ogr")
def uri(fname, extra): return "file:///" + os.path.join(IN, fname).replace("\\", "/") + "?type=csv&detectTypes=yes&crs=EPSG:32612&" + extra

iface.newProject(False)
proj = QgsProject.instance()
dist = QgsVectorLayer(uri("inspection_districts.csv", "wktField=wkt&geomType=polygon"), "districts", "delimitedtext")
bld = QgsVectorLayer(uri("buildings.csv", "xField=easting&yField=northing"), "buildings", "delimitedtext")
assert dist.isValid() and bld.isValid()
log.append(f"districts: {dist.featureCount()} records, CRS {dist.crs().authid()}; buildings: {bld.featureCount()} records, CRS {bld.crs().authid()}")
processing.run("native:savefeatures", {"INPUT": dist, "OUTPUT": p("inspection_districts_working"), "LAYER_NAME": "inspection_districts_working"})
processing.run("native:savefeatures", {"INPUT": bld, "OUTPUT": p("buildings_working"), "LAYER_NAME": "buildings_working"})
dw, bw = gpkg("inspection_districts_working"), gpkg("buildings_working")
proj.addMapLayers([dw, bw])

# validity check (native:checkvalidity) on the district polygons
chk = processing.run("native:checkvalidity", {"INPUT_LAYER": dw, "METHOD": 2, "VALID_OUTPUT": "TEMPORARY_OUTPUT",
        "INVALID_OUTPUT": "TEMPORARY_OUTPUT", "ERROR_OUTPUT": "TEMPORARY_OUTPUT"})
log.append(f"Validity check: valid districts={chk['VALID_COUNT']}, invalid={chk['INVALID_COUNT']}, errors={chk['ERROR_COUNT']}")

def join(pred, name):
    processing.run("native:joinattributesbylocation", {"INPUT": bw, "PREDICATE": [pred], "JOIN": dw,
        "JOIN_FIELDS": ["district_id", "district_name"], "METHOD": 0, "DISCARD_NONMATCHING": False, "PREFIX": "", "OUTPUT": p(name)})
    lyr = gpkg(name)
    pairs = sorted((f["building_id"], f["district_id"] if f["district_id"] not in (None, "") and str(f["district_id"]) != "NULL" else None) for f in lyr.getFeatures())
    log.append(f"{name}: rows={lyr.featureCount()}; pairs={pairs}")
join(5, "buildings_within_districts")        # are within
join(0, "buildings_intersects_districts")    # intersect

processing.run("native:fieldcalculator", {"INPUT": bw, "FIELD_NAME": "map_class", "FIELD_TYPE": 2, "FIELD_LENGTH": 30, "FIELD_PRECISION": 0,
    "FORMULA": "CASE WHEN coalesce(array_length(overlay_within('inspection_districts_working','district_id')),0)=1 THEN 'ASSIGNED_ONE_DISTRICT' "
               "WHEN coalesce(array_length(overlay_intersects('inspection_districts_working','district_id')),0)>1 THEN 'REVIEW_BOUNDARY_MULTIPLE' "
               "ELSE 'REVIEW_OUTSIDE_ALL' END", "OUTPUT": p("buildings_status")})
bs = gpkg("buildings_status")
log.append("buildings_status map_class: " + ", ".join(f"{f['building_id']}={f['map_class']}" for f in sorted(bs.getFeatures(), key=lambda x: x['building_id'])))
processing.run("native:extractbyexpression", {"INPUT": bs, "EXPRESSION": "\"map_class\" LIKE 'REVIEW%'", "OUTPUT": p("buildings_needing_review")})
log.append("buildings_needing_review: " + str(sorted(f["building_id"] for f in gpkg("buildings_needing_review").getFeatures())))

iface.newProject(False)
iface.addProject(os.path.join(BASE, "project", "lab-8.qgz"))
lay = QgsProject.instance().layoutManager().layoutByName("Lab8 District Assignment Map")
res = QgsLayoutExporter(lay).exportToPdf(os.path.join(BASE, "maps", "lab8_district_assignment_map.pdf"), QgsLayoutExporter.PdfExportSettings())
log.append(f"Map export result code: {res} (0 = success)")
log.append("QGIS version: " + Qgis.version())
open(os.path.join(BASE, "documentation", "qgis_run_log.txt"), "w").write("\n".join(log))
print("\n".join(log))

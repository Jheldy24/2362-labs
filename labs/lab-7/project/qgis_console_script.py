# QGIS 3.44 Python Console script for Lab 7 (run with: exec(open(r"<path>\qgis_console_script.py").read()))
# Runs the Processing Toolbox algorithms, writes persistent outputs, a log, and exports the map.
import os, processing
from qgis.core import QgsProject, QgsVectorLayer, QgsLayoutExporter
from qgis.utils import iface

BASE = r"C:\Users\kiara\RDP-Fall-2026\AIDA_2362_Kiara\labs\lab-7"
IN, OUT = os.path.join(BASE, "data", "input"), os.path.join(BASE, "data", "output")
log = []
for d in (OUT, os.path.join(BASE, 'maps'), os.path.join(BASE, 'documentation')): os.makedirs(d, exist_ok=True)
def p(name): return os.path.join(OUT, name + ".gpkg")
def csv_layer(name, fname):
    uri = "file:///" + os.path.join(IN, fname).replace("\\", "/") + "?type=csv&detectTypes=yes&xField=easting&yField=northing&crs=EPSG:32612"
    lyr = QgsVectorLayer(uri, name, "delimitedtext"); assert lyr.isValid(), fname; return lyr
def gpkg(name): return QgsVectorLayer(p(name) + "|layername=" + name, name, "ogr")
def ids(lyr): return sorted(f["id"] for f in lyr.getFeatures())

iface.newProject(False)
for _f in os.listdir(OUT):  # remove outputs from an earlier run so the tools can rewrite them
    if _f.lower().endswith(('.gpkg', '.gpkg-wal', '.gpkg-shm')):
        try: os.remove(os.path.join(OUT, _f))
        except OSError as e: print('could not remove', _f, e)
proj = QgsProject.instance()
for name, f in (("depot", "depot.csv"), ("facilities", "facilities.csv")):
    lyr = csv_layer(name, f); log.append(f"{name}.csv: {lyr.featureCount()} records, CRS {lyr.crs().authid()}")
    processing.run("native:savefeatures", {"INPUT": lyr, "OUTPUT": p(name + "_working"), "LAYER_NAME": name + "_working"})
depot_w, fac_w = gpkg("depot_working"), gpkg("facilities_working")
proj.addMapLayers([depot_w, fac_w])

for d in (1000, 1200):
    processing.run("native:buffer", {"INPUT": depot_w, "DISTANCE": d, "SEGMENTS": 5, "END_CAP_STYLE": 0, "JOIN_STYLE": 0,
                                     "MITER_LIMIT": 2, "DISSOLVE": False, "OUTPUT": p(f"depot_buffer_{d}m")})
    log.append(f"Buffer {d} m written: depot_buffer_{d}m.gpkg")

# distance (decides) + statuses
f1 = processing.run("native:fieldcalculator", {"INPUT": fac_w, "FIELD_NAME": "dist_m", "FIELD_TYPE": 0, "FIELD_LENGTH": 12, "FIELD_PRECISION": 3,
        "FORMULA": "distance($geometry, geometry(get_feature('depot_working','id','D2')))", "OUTPUT": "TEMPORARY_OUTPUT"})["OUTPUT"]
f2 = processing.run("native:fieldcalculator", {"INPUT": f1, "FIELD_NAME": "status_1000", "FIELD_TYPE": 2, "FIELD_LENGTH": 12, "FIELD_PRECISION": 0,
        "FORMULA": "CASE WHEN \"dist_m\" <= 1000 THEN 'INSIDE_ON' ELSE 'OUTSIDE' END", "OUTPUT": "TEMPORARY_OUTPUT"})["OUTPUT"]
f3 = processing.run("native:fieldcalculator", {"INPUT": f2, "FIELD_NAME": "status_1200", "FIELD_TYPE": 2, "FIELD_LENGTH": 12, "FIELD_PRECISION": 0,
        "FORMULA": "CASE WHEN \"dist_m\" <= 1200 THEN 'INSIDE_ON' ELSE 'OUTSIDE' END", "OUTPUT": "TEMPORARY_OUTPUT"})["OUTPUT"]
processing.run("native:fieldcalculator", {"INPUT": f3, "FIELD_NAME": "map_class", "FIELD_TYPE": 2, "FIELD_LENGTH": 16, "FIELD_PRECISION": 0,
        "FORMULA": "CASE WHEN \"dist_m\" <= 1000 THEN 'WITHIN_1000' WHEN \"dist_m\" <= 1200 THEN 'ADDED_1200' ELSE 'OUTSIDE_1200' END",
        "OUTPUT": p("facilities_distance")})
fd = gpkg("facilities_distance")
for d in (1000, 1200):
    processing.run("native:extractbyexpression", {"INPUT": fd, "EXPRESSION": f"\"dist_m\" <= {d}", "OUTPUT": p(f"facilities_selected_{d}m")})
    processing.run("native:extractbylocation", {"INPUT": fd, "PREDICATE": [0], "INTERSECT": gpkg(f"depot_buffer_{d}m"), "OUTPUT": p(f"facilities_buffer_check_{d}m")})
log.append("facilities_distance (all 6): " + ", ".join(f"{f['id']}={f['dist_m']:.3f}" for f in sorted(fd.getFeatures(), key=lambda x: x['id'])))
for d in (1000, 1200):
    a, b = gpkg(f"facilities_selected_{d}m"), gpkg(f"facilities_buffer_check_{d}m")
    log.append(f"{d} m selected by distance rule: {ids(a)} ({a.featureCount()}); buffer intersects check: {ids(b)} ({b.featureCount()})")

# open the project and export the map
iface.newProject(False)
iface.addProject(os.path.join(BASE, "project", "lab-7.qgz"))
lay = QgsProject.instance().layoutManager().layoutByName("Lab7 Service Area Map")
res = QgsLayoutExporter(lay).exportToPdf(os.path.join(BASE, "maps", "lab7_service_area_map.pdf"), QgsLayoutExporter.PdfExportSettings())
log.append(f"Map export result code: {res} (0 = success)")
log.append("QGIS version: " + __import__('qgis.core', fromlist=['Qgis']).Qgis.version())
open(os.path.join(BASE, "documentation", "qgis_run_log.txt"), "w").write("\n".join(log))
print("\n".join(log))

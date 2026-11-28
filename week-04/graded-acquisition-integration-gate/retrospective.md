# Week 4 retrospective

*Draft written from the files in this folder. Read it and edit it so it
reflects your own experience.*

1. **What changed between Part A and Part B?** Part A produced the framing,
   source audit, validity check, the `within` join and the planned changed
   variable. For the final package the `intersects` comparison was recorded in
   `outputs/changed-variable-comparison.csv`, an accessible map
   (`outputs/facility-zone-map.pdf`) was added, a project with relative paths
   was created (`qgis-project-reproducible.qgz`), CRS notes were added to
   `README-Kiara.md`, and the manifest, environment record and declarations
   were completed. The conditional decision did not change.

2. **Reviewer observation accepted, rejected or deferred?** None. No peer
   review was performed (see `peer-review-response.md`).

3. **Which parameter or assumption most changed the result?** None changed it:
   `within` and `intersects` gave the same five assignments because every
   point lies inside a zone. The assumption that matters most is
   the choice to treat the quarantined `legacy_access_paths` source as unusable
   and `service_zones` as conditional until its inventory record exists.

4. **What could still make the output look plausible but be wrong?** The
   assignments are correct for the synthetic layers but say nothing about real
   facilities. A point on a zone boundary, a wrong CRS assigned to the GeoJSON,
   or the one-to-one first-match join hiding an overlap between zones would
   still give five tidy rows; zones were checked for validity but not for
   overlap by this lab.

5. **What evidence is missing before operational use?** The legacy source's
   provenance, licence and geometry; a source-specific inventory record for
   `service_zones`; a current (non-synthetic) data snapshot; and confirmation
   from the data owner and affected communities.

6. **Accessibility, location privacy, community impact, Indigenous data
   authority.** The map uses shapes, hatch patterns and text labels as well as
   colour, has a text/table equivalent, and shows only synthetic locations.
   No real community or Indigenous data were used; any such data would need the
   relevant Nation or community authority and locally specific protocols
   (OCAP is First Nations-specific; CARE is a complement).

7. **AI assistance.** Claude was used to complete the final package; see
   `ai-declaration.md`. Verification: assignments were recomputed
   independently and match `outputs/*.gpkg`.

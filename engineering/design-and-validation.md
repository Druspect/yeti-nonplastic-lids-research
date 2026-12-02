# Engineering alternatives and validation

## Requirements
Retain existing standard 30 oz YETI press-fit cup; open sip path and vent; removable seal; no rigid plastic, adhesives, paints or hidden plastic on wetted surfaces. No pressure-tight closure in v1. Food-grade silicone gasket allowed. Not a leakproof product. Do not use prototypes with hot beverages until qualified.

## Architecture comparison
1. CNC 316L monolithic lid: best first engineering prototype; machined flange, skirt, gasket groove, rounded sip aperture and permanent vent. Metal lip heat transfer is the principal risk. Use existing gasket only if profile, retention and material suitability confirmed. 304 is a lower-cost alternative; 316L is corrosion-resistant but not automatically safer or certified by grade.
2. Spun/deep-drawn 304 or 316L shell: lower per-unit cost at volume, tooling and groove forming complexity; smooth rolled lip, no inaccessible seams. Obtain quotes after geometry validated.
3. Ceramic stoneware/porcelain: lower thermal conductivity, comfortable sip surface; firing shrinkage, glaze lead/cadmium migration, chipping and thermal shock require control. Design generous radii and compliant gasket; mold tooling likely.
4. Grade 2 titanium: lightweight, corrosion-resistant; expensive machining, galling/tool wear; thermal behavior still needs testing. Require traceable alloy and surface finish.
5. Borosilicate glass: visual inspection and low thermal expansion; breakage and sharp fragments; custom forming/annealing and impact validation required.
6. All-silicone molded lid: possible low-cost scalable path; not equivalent to gasket-only requirement, needs approval. Flexible flange can lift, collapse or tear. Verify cure, extractables, hot-water suitability and reinforcement material.
7. Hybrid steel core with removable ceramic or silicone mouthpiece: reduces heat transfer; avoid adhesive, hidden cavities, trapped liquid and loose parts. More complicated cleaning and tolerance stack.
8. Wood/bamboo: deprioritize due to porosity, coatings, swelling and sanitation; no verified food-contact finish or fit.
9. Metal additive manufacturing: geometry prototyping only until porosity, powder removal, surface finishing, alloy traceability and migration validated. Polymer 3D prints only for dry/cold dimensional mockups; never drink from them.

## Measurement worksheet (mm; all values TBD)
A flange OD; B skirt OD without gasket; C gasket free OD; D overall depth; E flange thickness; F gasket axial thickness. Also measure cup bore at 0/90 degrees and multiple depths; rim radius, taper, groove root OD/width/depth, gasket cross section, seating depth, removal clearance and sip/vent geometry. Measure at least three cups if available, repeat each reading. Prior estimates 4 inch outer and 3.7–3.8 inch inner are not manufacturing dimensions. Photograph caliper positions and record instrument resolution. No tolerance or gasket compression target until measured and gasket supplier consulted.

## Prototype gates
- P0: dry gauge or CAD mockup, check clearance, flange seating, no rocking.
- P1: machined metal with material certificate, deburred rounded edges, cleaned and passivated as appropriate. Inspect finish and groove; no sharp corners or crevices.
- P2: room-temperature water bench tests behind splash protection: repeated insertion/removal, retention force, tilt flow and vent blockage, gasket roll-out, cleaning access. Compare OEM baseline; reject unexpected dislodgement or unstable flow.
- P3: controlled thermal cycling with no human sipping, suitable PPE and containment, permanently open vent. Measure lip and accessible surface temperatures, dimensional change, retention, splash behavior and thermal shock. Never pressure-seal or shake hot liquid. Establish acceptance criteria with qualified product safety engineer before testing.
- P4: migration and sanitation evaluation by qualified laboratory for intended time/temperature and acidic beverages. Ceramic glaze lead/cadmium; silicone extractables; metals composition/corrosion. Check repeated cleaning, gasket wear and replacement.
- P5: independent review before human use or sales. Label upright use, not leakproof, max validated temperature and cleaning instructions. Do not imply YETI endorsement.

## Procurement / RFQ
Candidate shops: https://www.xometry.com/ , https://www.protolabs.com/ , https://www.pcbway.com/rapid-prototyping/ . No quotes obtained. Ask for quantities 1/5/25/100, material certificate, surface finish, passivation, edge radii, inspection report, clean packaging, shipping, tooling/setup and lead time. For ceramic request mold/shrinkage and glaze testing; for silicone request formulation, cure, food-contact declaration and extractables. Compare total landed cost per accepted part, not advertised unit price.

Regulatory reference: https://www.law.cornell.edu/cfr/text/21/177.2600 (repeated-use rubber articles; applicability depends on formulation/use; not blanket approval). 316L or platinum-cured claims alone do not establish food-contact compliance. BPA-free is not equivalent to plastic-free, and the project does not establish that OEM lids are unsafe.

## Concept cross section (not to scale)
    rounded sip aperture       permanent vent
    ________  ________________  ________
    |__________________________________| flange
        |                          |     insertion skirt
     (seal)                      (seal)  removable gasket
     |                                |  cup rim

Decision: prioritize commercial compatibility inquiry in parallel with measured CNC concept. No CAD manufacturing file until actual rim measurements exist.

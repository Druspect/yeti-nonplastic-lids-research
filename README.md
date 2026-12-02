# Yeti Non-Plastic Lids Research

**Open problem:** Find or design a working non-plastic lid (stainless, titanium, ceramic, glass, wood, etc.) for YETI Rambler tumblers that keeps plastic away from hot drinks. Focus on the 30 oz, with notes for the original-style 20 oz.

**User goal:** Replace the plastic MagSlider/Straw lids on existing YETIs because of concerns about plastics leaching into hot coffee. Prefer high-grade stainless (316 ideal), titanium or ceramic. Silicone is acceptable. Would rather keep the existing cups.

> ⚠️ **Do not use the YETI Cocktail Shaker Lid for hot drinks.** YETI says it's for cold drinks only: hot liquid builds pressure that can make the cap leak or eject, which is a scald hazard. It also doesn't fit the 30 oz. It is **not** a coffee solution.

## TL;DR (Dec 2026)

| Use case | Best option | What touches the coffee | Details |
|---|---|---|---|
| Hot coffee on the go, 30 oz, **today** | 100 % silicone stretch lid (e.g. O-Sip XL, fits 2.75–4.00") | Steel + silicone | [docs/01](docs/01-silicone-lids.md) |
| Hot coffee at a desk | Flat silicone suction cover, or a loose ~4.1"+ steel cover | Steel (+ silicone) | [docs/01](docs/01-silicone-lids.md) |
| A real metal lid that seals | **Machined 316 lid + silicone O-ring** (design, calculator and CAD included) | Steel + silicone O-ring | [docs/02](docs/02-custom-metal-lid.md) |
| Cheapest DIY metal version | Stainless dust cover + food-grade silicone band, drilled sip hole and vent | Steel + silicone | [docs/03 §E](docs/03-fabrication-alternatives.md) |
| Lighter or "highest grade" | Same design in Grade 2 titanium | Titanium + silicone | [docs/03 §B](docs/03-fabrication-alternatives.md) |
| Cold drinks, 20 oz | YETI Cocktail Shaker Lid (18/8 steel) | Steel | below |
| Willing to change cups | Titanium tumbler + silicone lid | Titanium + silicone | [docs/05](docs/05-alternative-vessels.md) |

**Key idea:** YETI's own lid is a rigid body with a silicone gasket that seals against the inner wall of the mouth. A metal lid just swaps the body material. Nobody sells one because rigid metal can't seal against a formed-sheet rim by itself, and stainless on stainless galls. Letting **only silicone touch the cup** fixes both ([why, in detail](docs/02-custom-metal-lid.md#why-a-plain-metal-disc-cant-work)).

## Repo contents
| Path | What it is |
|---|---|
| [docs/01-silicone-lids.md](docs/01-silicone-lids.md) | Silicone lid types, how they seal, buying checklist, break-in and care |
| [docs/02-custom-metal-lid.md](docs/02-custom-metal-lid.md) | Full custom-lid design: why it works, specs, how to measure, how to get it made, troubleshooting |
| [docs/03-fabrication-alternatives.md](docs/03-fabrication-alternatives.md) | 10 other ways to build it (titanium, double-wall, spun, retrofit, 3D-printed, ceramic, cast silicone…) compared |
| [docs/04-plastic-and-silicone-safety.md](docs/04-plastic-and-silicone-safety.md) | What the Tritan, PP and silicone research actually says, and a contact-risk ranking |
| [docs/05-alternative-vessels.md](docs/05-alternative-vessels.md) | Plastic-free vessels if switching is OK, plus a ruled-out list |
| [tools/lid_calc.py](tools/lid_calc.py) | O-ring gland calculator: enter your measured mouth ID, get plug, groove and O-ring sizes and a squeeze check |
| [cad/yeti30_lid.scad](cad/yeti30_lid.scad) | Parametric OpenSCAD model of the custom lid |

Quick start for the custom lid:
```bash
python3 tools/lid_calc.py --bore 3.73        # replace 3.73 with YOUR caliper reading
# copy the output into cad/yeti30_lid.scad, render, export STEP/STL
```

## Key findings

### Official YETI options
- **Cocktail Shaker Lid:** 18/8 (304) stainless, double-wall, leak-resistant, twist cap and strainer. **Cold drinks only**, and YETI recommends it for pouring rather than drinking. Fits the 20 oz Tumbler, 20 oz Stackable Cup, 10 oz Lowball, 10 oz Stackable Mug, 16 oz Stackable Pint, 24 oz Mug and 25 oz Straw Mug. **Not the 30 oz.**
- **30 oz MagSlider / Slider lid:** YETI lists MagSlider lids as polypropylene #5 and Eastman Tritan. The 30 oz slider lid is Tritan with a silicone gasket. Not leakproof.
- **Stronghold Lid** (30 oz Travel Mug): Tritan, threaded rim. Doesn't fit the press-fit 30 oz Tumbler.
- YETI bodies are 18/8 (304). YETI makes no 316 lids.

### Third-party options
- **Silicone stretch lids work** on the 30 oz and are rated for hot drinks. Many "silicone" tumbler lid listings are really plastic with a silicone ring, so check for "100 % silicone."
- **No rigid metal, ceramic, titanium or glass drinking lid** that press-fits and seals on the 30 oz rim was found. Every "30 oz Yeti replacement lid" is plastic (AS, Tritan, ABS, PP). "Stainless steel" in the title means the tumbler.
- **Stainless dust covers** (~3.7–4.3") sit on top. They keep heat in, but don't seal and have no sip opening.

### Rim dimensions (approximate, **measure your own**)
- 30 oz Rambler: ~3.92–4.0" lip OD, ~3.73" mouth ID (per one lid seller), ~7.875" tall.
- 20 oz: ~3.4–3.5" mouth.

## Open questions / call for collaboration
- Fit-test results for `cad/yeti30_lid.scad` on real cups (post your caliper readings and which O-ring worked).
- Anyone with a lathe: a 316 or titanium prototype with photos.
- Small makers or Etsy shops making metal lids for this rim (none found yet; "custom Yeti lids" there are plastic).
- Independent leaching data for Tritan or PP under realistic hot-coffee conditions (~70–85 °C, repeated dishwasher cycles).
- The SilverAnt titanium tumbler's lid material, and whether the Elemental ceramic-lid tumbler has plastic in contact with the drink.

## Sources
Searches done Dec 2026 across yeti.com (product pages, Cocktail Shaker FAQ, manufacturing FAQ), REI, Academy, Ace, Dick's, Walmart, Amazon, Etsy and eBay listings, Klean Kanteen, Pura and Grove product pages, and technical references:
- Bittner GD et al., *Environ Health* 2014;13:103 and 13:41 (estrogenic activity from BPA-free resins, including Tritan).
- Eastman Tritan estrogenic/androgenic activity literature (TRS-4148, TRS-274; *Food Chem Toxicol* vol. 50, 2012).
- 21 CFR 177.2600, "Rubber articles intended for repeated use" (eCFR).
- Parker O-Ring Handbook (static male gland design); Marco Rubber and Apple Rubber gland design guides (squeeze, stretch, fill, surface finish).
- Galling guidance: ASSDA Technical FAQ 5, Fastenal, The Fabricator.
- Silicone siloxane migration: *Journal of Hazardous Materials* bakeware study (2025) and Food Packaging Forum review.
- Smooth-On food-safe silicone list and processing bulletin.

**Repo purpose:** share this research so other AIs, makers or engineers can propose solutions, designs or new product finds. PRs and issues welcome.

Last updated: December 2, 2026

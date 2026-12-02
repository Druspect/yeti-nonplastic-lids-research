# Option 2: A custom metal lid that actually seals

**Bottom line:** Nobody sells a metal lid for the 30 oz Rambler, but making one is a plain lathe job. **Copy what YETI's own lid already does:** a rigid body and a silicone gasket that seals against the inner wall of the mouth. The only change is the body material, steel or titanium instead of Tritan.

Files in this repo:
- [`tools/lid_calc.py`](../tools/lid_calc.py) works out plug, groove and O-ring sizes from your measured mouth ID, and checks squeeze across cup-to-cup variation.
- [`cad/yeti30_lid.scad`](../cad/yeti30_lid.scad) is a parametric OpenSCAD model you can export for a machinist or a fit-test print.

## Why a plain metal disc can't work
1. **Rigid-on-rigid can't seal.** The Rambler's mouth is formed sheet steel, not a precision bore. It varies by thousandths of an inch between cups and is slightly out of round. A metal plug that fits one cup snugly will be loose in the next, and no metal-to-metal fit seals liquid.
2. **Stainless on stainless galls.** Austenitic stainless (304, 316) has a self-forming oxide film. Under sliding pressure, two stainless surfaces can cold-weld and tear ("galling"). Galling guides note it happens most often when both parts are 300-series stainless, which is exactly a 316 lid pressed into an 18/8 cup. A tight metal press-fit could seize, or score your cup.
3. **Hot coffee pressurizes a sealed cup.** That's the reason YETI rates its steel Cocktail Shaker Lid for cold drinks only. Any sealed lid for coffee needs a vent.

All three go away if **only silicone touches the cup** and the lid has a vent.

## The design

```
           sip hole                    1/16" steam vent
              │                            │
   ┌──────────▼────────────────────────────▼──────────┐  ← flange rests on lip (≈4.12" OD)
   └──┐   ┌──────────── hollow underside ────────┐  ┌──┘
      │   │                                      │  │
      │ ● │  ← silicone O-ring in groove          │ ●│   plug drops ~0.45" into mouth
      │   │                                      │  │
      └───┘                                      └──┘
```

| Feature | Spec (starting point) | Why |
|---|---|---|
| Body material | 316/316L stainless bar | 2–3 % molybdenum gives better pitting resistance than the cup's 304. It's the "higher grade" you asked for, and the different grade from the cup also helps against galling |
| Flange | Lip OD + 0.12", 0.08" thick | Sets how deep the lid goes, so the O-ring squeeze is always the same |
| Plug OD | Mouth ID − 0.010" | Close enough to keep the O-ring from rolling out, with no metal contact |
| Groove | Sized by `lid_calc.py` | ~20 % squeeze, ~2 % stretch, <85 % fill, the usual static O-ring rules |
| O-ring | FDA 21 CFR 177.2600 silicone (VMQ), 0.139" cross-section | Silicone for heat. A 0.139" (or 0.210") section tolerates the cup's loose dimensions better than a thin one |
| Sip hole | ~7/16" near the edge, with a silicone push-in stopper on a tether | Plain, cleanable, and no moving parts in contact with the coffee |
| Steam vent | 1/16" hole opposite the sip hole | Stops pressure building from hot coffee (the shaker-lid failure mode) |
| Surface finish | Plug ≤ 32 Ra; electropolish or #4 brush overall; **passivate** | 32 Ra is the usual finish for O-ring surfaces that seal liquid. Passivation restores the protective oxide after machining |
| Edges | Break or chamfer all of them, especially the sip hole and groove | Lip comfort, and no cuts to the O-ring when you fit it |

**Worked example** (mouth ID 3.730", the figure one lid seller lists for 30 oz Ramblers; **measure your own**):

```
$ python3 tools/lid_calc.py --bore 3.73
Plug OD                  : 3.720 in
Groove root diameter     : 3.510 in
Groove depth (into plug) : 0.105 in
Groove width             : 0.193 in
O-ring ID to buy         : ~3.439 in
Squeeze for 3.720 / 3.730 / 3.740" mouths: 23.6 / 20.0 / 16.4 %  → all ok
```

### How to measure your cup (the step that decides whether it works)
1. Use digital calipers on the inside jaws. Measure the mouth ID **about 0.25" below the lip**, where the O-ring will sit. Rambler walls taper inward going down, so a measurement right at the lip reads too large.
2. Take 3 readings at 60° apart and average them. The spread tells you how out-of-round it is.
3. Measure both cups. If they differ by more than ~0.02", use `--cs 0.210`, which tolerates more variation.
4. Measure the lip OD for the flange.

### What it will be like to use
- **Weight:** as modeled (hollow underside), roughly 7–8 oz in 316, about 4–5 oz in titanium (my estimates from volume × density). That's noticeably heavier than the plastic lid. Make the flange 0.06" thick and the plug 0.35" deep to save ~25 %.
- **Heat:** steel conducts heat roughly 50–80× better than Tritan, so the top will run warm, near drinking temperature, and the coffee will lose more heat through the lid than with the stock one. If that bothers you, see the double-wall and silicone-topped alternatives in [03-fabrication-alternatives.md](03-fabrication-alternatives.md).
- **Seal:** splash-proof and tip-resistant once the stopper is in. It won't be fully leakproof, because the vent hole is open on purpose.
- **Cleaning:** dishwasher-safe. Pop the O-ring out now and then and clean the groove.

## Getting it made
1. **Measure**, run `lid_calc.py`, and put the numbers into `yeti30_lid.scad`.
2. **Fit-test first**, with a 3D print or a cheap aluminum or Delrin turning. Check that it presses in with firm thumb pressure, comes out without tools, and holds water upside-down for 10 s with the stopper and vent taped. **Never drink from the test piece.** Prints are porous and are not food-safe.
3. **Final part:** take a 1-page drawing (OD, groove, holes, finish, "316L, passivate per ASTM A967, break all edges") to a local machine shop. The Permian Basin is full of shops that turn stainless every day. Or upload a STEP file to an online service. Xometry, for example, gives instant CNC quotes and offers passivation as an add-on.
4. **Cost and time:** one-off turned stainless parts usually cost far more each than a batch. Ask for a quote on 1, 2 and 4 pieces. The second part is usually much cheaper than the first. (No price given here because quotes vary too much. Get two.)
5. **Final test:** fill with hot tap water, fit the lid, and check for weeping at the O-ring and for pressure at the vent. Then do a full dishwasher cycle and re-check the fit.

## Failure modes and fixes
| Symptom | Likely cause | Fix |
|---|---|---|
| Too hard to push in | Too much squeeze, or the mouth is smaller than measured | Smaller O-ring cross-section, or deepen the groove 0.005" |
| Leaks at the rim | Too little squeeze, or an out-of-round mouth | Use a 0.210" O-ring, or a softer (~40A) O-ring |
| O-ring rolls out on removal | Groove too wide or too much stretch | Narrow the groove, or pick the O-ring with less stretch |
| Coffee spurts from the sip hole when capped | No vent, or vent blocked | Clear the vent, and wait 60 s after pouring before capping |

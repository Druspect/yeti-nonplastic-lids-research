#!/usr/bin/env python3
"""
O-ring plug lid calculator for a YETI Rambler (or any press-in tumbler).

Give it the mouth inner diameter you measured with calipers (at the depth where
the O-ring will sit, about 0.25" below the lip) and it works out:
  - plug outer diameter
  - groove root diameter and width
  - the O-ring inner diameter to buy
  - squeeze across a range of mouth sizes (cups vary, so check the spread)

Rules of thumb used (static radial "male" gland, low pressure):
  - squeeze 18-25 % of cross-section (target 20 %)
  - installed stretch 0-5 % on the O-ring ID (target ~2 %)
  - groove fill under ~85 %
  - liquid-sealing surface finish 32 Ra or better
These follow published O-ring gland guidance (Parker O-Ring Handbook,
Marco Rubber / Apple Rubber gland design notes). They are starting points for a
prototype, not a certified design: test-fit in aluminum or Delrin first.

Usage:
  python3 lid_calc.py --bore 3.73
  python3 lid_calc.py --bore 3.73 --cs 0.210 --bore-tol 0.015
All dimensions are in inches.
"""
import argparse
import math


def effective_cs(cs: float, stretch: float) -> float:
    """Cross-section after stretching, assuming the ring keeps its volume."""
    return cs / math.sqrt(1.0 + stretch)


def design(bore: float, cs: float, squeeze: float, stretch: float,
           clearance: float) -> dict:
    plug_od = bore - clearance                      # diametral clearance
    # Work out the groove so the stretched ring gets the target squeeze.
    # Iterate because stretch depends on groove diameter.
    groove_dia = bore - 2 * cs * (1 - squeeze)
    oring_id = groove_dia / (1 + stretch)
    for _ in range(20):
        actual_stretch = groove_dia / oring_id - 1
        cs_eff = effective_cs(cs, actual_stretch)
        groove_dia = bore - 2 * cs_eff * (1 - squeeze)
    gland_depth = (bore - groove_dia) / 2           # bore wall to groove root
    groove_depth = (plug_od - groove_dia) / 2       # as cut into the plug
    groove_width = round(1.35 * cs + 0.005, 3)      # typical static, no backup ring
    fill = (math.pi * (cs_eff / 2) ** 2) / (groove_width * gland_depth)
    return dict(plug_od=plug_od, groove_dia=groove_dia, gland_depth=gland_depth,
                groove_depth=groove_depth, groove_width=groove_width,
                oring_id=oring_id, cs_eff=cs_eff, stretch=actual_stretch,
                fill=fill)


def squeeze_at(bore: float, groove_dia: float, cs_eff: float) -> float:
    gland = (bore - groove_dia) / 2
    return (cs_eff - gland) / cs_eff


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--bore", type=float, required=True,
                   help="measured mouth inner diameter at seal depth (in)")
    p.add_argument("--cs", type=float, default=0.139,
                   help="O-ring cross-section (in). 0.139 or 0.210 are common")
    p.add_argument("--squeeze", type=float, default=0.20)
    p.add_argument("--stretch", type=float, default=0.02)
    p.add_argument("--clearance", type=float, default=0.010,
                   help="diametral clearance plug-to-bore (in)")
    p.add_argument("--bore-tol", type=float, default=0.010,
                   help="+/- variation to check between cups (in)")
    a = p.parse_args()

    d = design(a.bore, a.cs, a.squeeze, a.stretch, a.clearance)
    print(f"Mouth ID (measured)      : {a.bore:.3f} in  ({a.bore*25.4:.2f} mm)")
    print(f"O-ring cross-section     : {a.cs:.3f} in  (stretched: {d['cs_eff']:.4f})")
    print(f"Plug OD                  : {d['plug_od']:.3f} in  ({d['plug_od']*25.4:.2f} mm)")
    print(f"Groove root diameter     : {d['groove_dia']:.3f} in  ({d['groove_dia']*25.4:.2f} mm)")
    print(f"Groove depth (into plug) : {d['groove_depth']:.3f} in")
    print(f"Groove width             : {d['groove_width']:.3f} in")
    print(f"O-ring ID to buy         : ~{d['oring_id']:.3f} in  "
          f"(pick the nearest standard size giving 0-5 % stretch)")
    print(f"Installed stretch        : {d['stretch']*100:.1f} %")
    print(f"Groove fill              : {d['fill']*100:.0f} %  (keep under ~85 %)")
    print()
    print("Squeeze across cup-to-cup variation:")
    for delta in (-a.bore_tol, 0.0, a.bore_tol):
        b = a.bore + delta
        s = squeeze_at(b, d["groove_dia"], d["cs_eff"])
        flag = "ok" if 0.12 <= s <= 0.30 else "CHECK"
        print(f"  mouth {b:.3f} in -> squeeze {s*100:5.1f} %  {flag}")
    print()
    print("Material: FDA 21 CFR 177.2600-compliant silicone (VMQ) O-ring, "
          "ideally platinum-cured. Boil or bake it before first use.")


if __name__ == "__main__":
    main()

# Alternatives to the machined 316 lid

The CNC-turned 316 lid in [02-custom-metal-lid.md](02-custom-metal-lid.md) is the best mix of seal, durability and achievability. Here's every other route considered, with honest trade-offs. Cost is relative ($ = under the price of a new tumbler, $$$ = several times that). Get real quotes.

| Route | Seal | Cost | Effort | Weight | Verdict |
|---|---|---|---|---|---|
| **A. CNC-turned 316 + silicone O-ring** | Good | $$–$$$ | Medium | Heavy | **Recommended custom route** |
| B. CNC-turned titanium (Grade 2) + O-ring | Good | $$$ | Medium | ~45 % lighter | Best premium option |
| C. Double-wall steel lid (two pieces, welded) | Good | $$$+ | High | Medium | Only if lid heat really bothers you |
| D. Spun or deep-drawn steel shell + silicone gasket | Good | $ each in volume, high setup cost | High | Light | Right way to *produce* many, overkill for two |
| E. Retrofit a stainless dust cover + silicone band | Fair | $ | Low | Light | Best cheap DIY |
| F. Steel lid with a silicone top cap | Good | $$–$$$ | Medium | Heavy | Fixes the hot-lid problem with A or B |
| G. Metal 3D print (DMLS 316L) | Good after machining | $$$ | Medium | Medium | Only for shapes a lathe can't make |
| H. Ceramic lid + silicone sleeve | Fair | $–$$ | Medium | Medium | Possible with a potter. Fragile |
| I. DIY cast all-silicone lid | Good | $ | Medium | Light | Possible, with material caveats |
| J. Wood / glass | Poor | — | — | — | Not recommended |

## B. Titanium (Grade 2, commercially pure)
- **Why:** the most inert common metal for food contact, and about 45 % lighter than stainless. (Titanium galls badly too, but this design never lets metal rub on metal. Only the O-ring touches the cup.)
- **Trade-offs:** harder and slower to machine, so expect a higher quote and fewer shops willing to take it. Grade 2 conducts heat about as well as 316, so it **won't** fix the hot-lid issue (only titanium alloys like Ti-6Al-4V conduct much less, and they're less common for food contact).
- **Same design:** swap the material in the drawing and leave the geometry alone.

## C. Double-wall (air-gap or vacuum) steel lid
- **Why:** YETI's own steel shaker lid uses double-wall, air-filled insulation. An air gap stops the top getting hot and keeps the coffee warm longer.
- **How:** turn a plug body and a separate top disc, then TIG or laser weld the rim. Vacuum insulation needs a sealed evacuation port, which is beyond a normal shop.
- **Trade-offs:** much harder to make, the weld must be ground smooth and passivated, and a pinhole leak lets water into the gap.

## D. Spun or deep-drawn shell
- **How:** a metal spinner forms a thin 304/316 sheet into a top-hat shape over a lathe mandrel. A molded or O-ring silicone gasket sits on the outside of the "hat."
- **Why it's interesting:** this is how a real product would be made: light, cheap per part, and it looks like a factory lid.
- **Why not for you:** the mandrel and setup cost only pays off over dozens or hundreds of parts. It's worth knowing about if this repo ever turns into a small product.

## E. Retrofit a stainless dust cover (cheapest real seal)
- **How:** buy a domed 304 stainless cup cover slightly wider than the lip (~4.1–4.3"). Stretch a **food-grade silicone band or a large silicone O-ring** around its underside, so it sits just inside the mouth like a plug, or glue a flat silicone gasket ring under the rim with a food-safe silicone adhesive (most RTVs aren't rated for food contact, so check the TDS).
- **Trade-offs:** you have to drill a sip hole and a vent (fine with a step bit, then deburr well). Sealing depends on how well the band stays put. It's a good weekend test of the concept before paying for machining.

## F. Steel lid with a silicone top cap
- **How:** take design A or B and stretch a thin silicone cap over the flange (like a stretch lid, but over the metal lid), with matching holes. Silicone conducts heat roughly 50–80× less than steel.
- **Trade-offs:** the coffee still only touches steel and the O-ring. The cap is just a cool grip surface and adds some insulation.

## G. Metal 3D printing (DMLS / SLM 316L)
- **Why:** it can make internal channels, an integrated slider track, or a hollow lattice that a lathe can't.
- **Trade-offs:** as-printed surfaces are rough and porous. Food-contact and sealing faces must be machined and polished afterwards, so you pay for printing *and* machining. For a round lid, plain turning wins.

## H. Ceramic
- **How:** a potter throws or slip-casts a cap with a short plug. A silicone sleeve or band over the plug takes up the size variation (clay shrinks 10–15 % in firing, so you can't hit a press-fit dimension).
- **Trade-offs:** breaks if dropped. The glaze must be **lead- and cadmium-free and food-safe**, so ask the potter for their glaze spec. It's heavy-ish, and it insulates better than steel.
- YETI's DuraSip ceramic-*lined* cups still use plastic lids, so there's no factory version.

## I. DIY cast all-silicone lid
- **How:** 3D-print a two-part mold, then cast a food-safe **platinum-cure** silicone. Smooth-On lists Smooth-Sil 940/950/960, Sorta-Clear 18/37/40 and the Equinox series as compliant with 21 CFR 177.2600. Make a plug-style lid with an integral sip spout.
- **Caveats:** Smooth-On's food-safe list notes some of these are for **dry food and water/ice only, no fatty foods**, and coffee with cream is fatty. Food-safe use also needs proper mixing, degassing and the **post-cure** (heat cure) in the processing bulletin. A molded commercial silicone lid is the better choice unless you enjoy the project.

## J. Wood and glass
- **Wood:** steam swells and cracks it, and a sealing finish is usually synthetic.
- **Glass:** nobody makes one for this rim, and making one isn't practical outside a glass studio. It's also fragile and conducts heat about as well as ceramic.

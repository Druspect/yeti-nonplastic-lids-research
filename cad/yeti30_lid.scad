// Parametric metal plug lid for a YETI Rambler 30 oz tumbler
// Steel (or titanium) body + one silicone O-ring does the sealing.
//
// 1. Measure YOUR cup's mouth ID with calipers ~0.25" below the lip.
// 2. Run:  python3 tools/lid_calc.py --bore <your ID>
// 3. Copy the numbers into the "From lid_calc.py" block below.
// 4. Render (F6) and export STEP/STL for the machinist, or a print for test-fitting.
//
// Units: inches in the parameters, converted to mm for OpenSCAD.
// Prototype in aluminum/Delrin or a 3D print for FIT ONLY (never drink from a print).

IN = 25.4;
$fn = 180;

// ---------- Measured from your cup ----------
lip_od      = 4.00;   // outer diameter of the rim lip
// ---------- From lid_calc.py (defaults are for bore = 3.730) ----------
plug_od      = 3.720;
groove_dia   = 3.510; // groove root diameter
groove_width = 0.193;
// ---------- Design choices ----------
flange_overhang = 0.06;  // flange sticks out past the lip on each side
flange_t        = 0.080; // flange (top plate) thickness
plug_depth      = 0.45;  // how far the plug drops into the mouth
web_t           = 0.070; // steel left between groove root and the hollow underside
top_t           = 0.080; // thickness of the flat top plate
groove_z        = 0.24;  // groove centre, measured down from the flange top
sip_d           = 0.44;  // sip hole (about 7/16")
sip_inset       = 0.28;  // sip hole centre, inward from the pocket wall
vent_d          = 0.0625;// 1/16" steam vent opposite the sip hole
edge_chamfer    = 0.02;  // break every edge, especially the sip hole

flange_od = lip_od + 2*flange_overhang;
total_h   = flange_t + plug_depth;
recess_d  = groove_dia - 2*web_t;   // underside pocket; groove can never break through

module body() {
    // flange
    translate([0,0,plug_depth*IN])
        cylinder(d=flange_od*IN, h=flange_t*IN);
    // plug, with a lead-in chamfer at the bottom so the O-ring slides in
    cylinder(d1=(plug_od-0.04)*IN, d2=plug_od*IN, h=0.04*IN);
    translate([0,0,0.04*IN])
        cylinder(d=plug_od*IN, h=(plug_depth-0.04)*IN + 0.01);
}

module groove() {
    zc = (total_h - groove_z)*IN;
    translate([0,0,zc - groove_width*IN/2])
        difference() {
            cylinder(d=(plug_od+0.1)*IN, h=groove_width*IN);
            translate([0,0,-0.1]) cylinder(d=groove_dia*IN, h=groove_width*IN+0.2);
        }
}

module recess() {
    // hollow the plug from UNDERNEATH: flat, easy-clean top; saves ~half the weight
    translate([0,0,-0.1])
        cylinder(d=recess_d*IN, h=(total_h - top_t)*IN + 0.1);
}

module holes() {
    r_sip  = recess_d/2 - sip_inset;
    // sip hole through the top plate, into the hollow underside
    translate([r_sip*IN,0,(total_h - top_t - 0.05)*IN])
        cylinder(d=sip_d*IN, h=(top_t+0.1)*IN);
    // steam vent on the opposite side
    translate([-(recess_d/2 - 0.15)*IN,0,(total_h - top_t - 0.05)*IN])
        cylinder(d=vent_d*IN, h=(top_t+0.1)*IN);
}

difference() {
    body();
    groove();
    recess();
    holes();
}

// Sanity checks printed to the console
echo(str("Flange OD = ", flange_od, " in; total height = ", total_h, " in"));
echo(str("Groove land below groove = ",
         (total_h - groove_z - groove_width/2) - 0.04, " in (keep > 0.08)"));
echo(str("Steel web under groove = ", (groove_dia - recess_d)/2, " in (keep >= 0.06)"));
echo(str("Sip hole centre to outer edge = ", flange_od/2 - (recess_d/2 - sip_inset), " in"));

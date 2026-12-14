// ============================================================
//  A603 Carrier Board + Jetson Orin Nano Enclosure
//  PCB: 87mm x 52mm (Seeed datasheet)
//  Port positions from user measurements, April 2026
//
//  HOW TO USE:
//    1. Open in OpenSCAD (openscad.org - free)
//    2. F5 = preview,  F6 = full render
//    3. Set RENDER = "bottom" then File > Export > Export as STL
//    4. Set RENDER = "lid"    then export again
//    5. Print both, fasten lid with 4x M3 screws
// ============================================================

RENDER = "both"; // "bottom" | "lid" | "both"

// ── PCB ─────────────────────────────────────────────────────
pcb_l         = 89;   // 87mm + 2mm extra clearance
pcb_w         = 54;   // 52mm + 2mm extra clearance
pcb_t         = 1.6;
module_h      = 22;   // Orin Nano module height above PCB surface

// ── ENCLOSURE ───────────────────────────────────────────────
wall          = 2.5;
floor_h       = 2.5;
standoff_h    = 3.0;
lid_h         = 4.0;
fit           = 0.5;

box_l = pcb_l + fit*2 + wall*2;
box_w = pcb_w + fit*2 + wall*2;
box_h = floor_h + standoff_h + pcb_t + module_h + 8;  // +5mm height

pcb_z = floor_h + standoff_h; // Z of PCB bottom surface

// ── MOUNT HOLES (M3) ────────────────────────────────────────
mi     = 3.5;
md     = 3.2;
post_d = 7.0;

// ── PORT POSITIONS ──────────────────────────────────────────
//
// LONG SIDE (front face, 87mm) left → right:
//   Ethernet  starts 14.5mm from left, 16.5mm wide  → cx 22.75
//   USB-A     starts ~34mm  from left, 15mm wide    → cx 41.5
//   HDMI      ends   16mm   from right,15.5mm wide  → cx 63.25
//
// SHORT END (left face, 52mm) left → right:
//   Micro-USB 16mm from left edge, 9mm wide         → cy 20.5
//   9mm gap
//   C7 power  7.5mm from right edge, 28mm wide      → cy 30.5

// Ethernet
eth_cx = 22.75;  eth_w = 16.5;  eth_h = 14.0;
eth_z  = pcb_z - 1;

// Stacked USB-A
usb_cx = 41.5;   usb_w = 15.5;  usb_h = 17.0;
usb_z  = pcb_z - 2;   // lowered 1mm

// HDMI
hdmi_cx = 63.25; hdmi_w = 15.5; hdmi_h = 7.5;
hdmi_z  = pcb_z + pcb_t + 5;  // raised 4mm

// Micro-USB — 16mm from left edge when facing the end
// "left when facing" = back of PCB = high Y
// center = 52 - 16 - 4.5 = 31.5mm from front PCB edge
ub_cy = 33.5;    ub_w = 9.5;    ub_h = 4.5;   // moved +2mm in Y
ub_z  = pcb_z + pcb_t + 7;

// C7 figure-8 power — moved +2mm in Y, wider in Y direction
c7_cy  = 15.0;                 // moved +2mm in Y
c7_lobe_w = 6.75;
c7_lobe_h = 10.5;              // increased 4mm in Y direction
c7_lobe_r = 2.5;
c7_gap    = 2.75;
c7_z      = pcb_z + pcb_t + 4.5;  // lowered 1.5mm

// ── SNAP LIP PARAMETERS ─────────────────────────────────────
// The lip is a thin ring that rises above the box top.
// The lid skirt drops down inside the inner cavity.
// Inner cavity = box_l - wall*2 wide (the hollow space)
lip_depth    = 2.0;    // how far lid skirt inserts into box
lip_t        = 1.2;    // thickness of lip ring
lip_fit      = 0.3;    // clearance between lid skirt outer face and inner wall
// Fingernail groove on both short ends
groove_w     = 20.0;   // width of fingernail groove
groove_d     = 2.5;    // depth of groove into outer wall
groove_h     = 3.0;    // height of groove

// ── HELPERS ─────────────────────────────────────────────────
module rbox(l, w, h, r=2) {
    hull()
        for (x=[r, l-r], y=[r, w-r])
            translate([x, y, 0]) cylinder(r=r, h=h, $fn=32);
}

module standoff(h) {
    difference() {
        cylinder(d=post_d, h=h, $fn=24);
        cylinder(d=md,     h=h+1, $fn=24);
    }
}

// C7 figure-8 cutout extruded along X axis
module c7_cutout(depth) {
    lobe_rx = c7_lobe_w / 2;
    lobe_ry = c7_lobe_h / 2;
    bridge_h = c7_lobe_h * 0.45;
    union() {
        translate([0, -c7_gap/2, 0])
            scale([1, lobe_ry/lobe_rx, 1])
                cylinder(r=lobe_rx, h=depth, $fn=48);
        translate([0, c7_gap/2, 0])
            scale([1, lobe_ry/lobe_rx, 1])
                cylinder(r=lobe_rx, h=depth, $fn=48);
        translate([0, -c7_gap/2, -bridge_h/2])
            cube([depth, c7_gap, bridge_h], center=false);
        translate([-depth/2, -c7_gap/2, -bridge_h/2])
            cube([depth, c7_gap, bridge_h]);
    }
}

// Convenience offsets into box coordinate space
function bx(pcb_cx) = wall + fit + pcb_cx;
function by(pcb_cy) = wall + fit + pcb_cy;

// Corner positions for standoffs / screw holes
corner_posts = [
    [wall+fit+mi,       wall+fit+mi      ],
    [wall+fit+pcb_l-mi, wall+fit+mi      ],
    [wall+fit+mi,       wall+fit+pcb_w-mi],
    [wall+fit+pcb_l-mi, wall+fit+pcb_w-mi]
];

// ── BOTTOM ──────────────────────────────────────────────────
module bottom() {
    difference() {
        union() {
            rbox(box_l, box_w, box_h);

            // Thin lip ring around inner cavity top edge
            // Sits flush with inner wall, stands lip_depth above box_h
            // Lid skirt fits inside inner cavity, lip ring guides it
            translate([wall, wall, box_h - lip_depth])
                difference() {
                    rbox(box_l - wall*2, box_w - wall*2, lip_depth + 0.01, r=1.5);
                    translate([lip_t, lip_t, -0.01])
                        rbox(box_l - wall*2 - lip_t*2,
                             box_w - wall*2 - lip_t*2,
                             lip_depth + 0.1, r=1.0);
                }
        }

        // Hollow interior
        translate([wall, wall, floor_h])
            rbox(box_l-wall*2, box_w-wall*2, box_h-floor_h+1, r=1.5);

        // ── FRONT FACE (Y=0) ─────────────────────────────────
        translate([bx(eth_cx)-eth_w/2, -1, eth_z])
            cube([eth_w, wall+2, eth_h]);
        translate([bx(usb_cx)-usb_w/2, -1, usb_z])
            cube([usb_w, wall+2, usb_h]);
        translate([bx(hdmi_cx)-hdmi_w/2, -1, hdmi_z])
            cube([hdmi_w, wall+2, hdmi_h]);

        // ── SHORT END (X=0) ──────────────────────────────────
        translate([-1, by(ub_cy)-ub_w/2, ub_z])
            cube([wall+2, ub_w, ub_h]);
        translate([-1, by(c7_cy), c7_z + c7_lobe_h/2])
            rotate([0, 90, 0])
                c7_cutout(wall+2);

        // ── FINGERNAIL GROOVES on both short ends ─────────────
        // Left end (X=0) — groove in outer wall
        translate([-1, box_l/2 - groove_w/2, box_h - groove_h])
            cube([groove_d + 1, groove_w, groove_h + 1]);

        // Right end (X=box_l) — groove in outer wall
        translate([box_l - groove_d, box_w/2 - groove_w/2, box_h - groove_h])
            cube([groove_d + 1, groove_w, groove_h + 1]);
    }

    // PCB standoff posts
    for (p = corner_posts)
        translate([p[0], p[1], floor_h])
            standoff(standoff_h);

    // Support shelf along back wall
    translate([wall, box_w - wall - 10, floor_h])
        cube([box_l - wall*2, 10, 5.0]);
}

// ── LID ─────────────────────────────────────────────────────
fan_hole_cx  = box_l / 2;
fan_hole_cy  = wall + fit + 21;
fan_hole_l   = 58 + 4;
fan_hole_w   = 40 + 1;
fan_corner_r = 3;

module lid() {
    difference() {
        union() {
            // Main lid plate
            rbox(box_l, box_w, lid_h);

            // Skirt drops down inside inner cavity
            // Outer face of skirt = inner face of box wall - lip_fit
            // Skirt sits inside the lip ring
            translate([wall + lip_fit, wall + lip_fit, -lip_depth])
                difference() {
                    rbox(box_l - wall*2 - lip_fit*2,
                         box_w - wall*2 - lip_fit*2,
                         lip_depth, r=1.0);
                    translate([lip_t, lip_t, -0.01])
                        rbox(box_l - wall*2 - lip_fit*2 - lip_t*2,
                             box_w - wall*2 - lip_fit*2 - lip_t*2,
                             lip_depth + 0.1, r=1.0);
                }
        }

        // Fan hole
        translate([fan_hole_cx - fan_hole_l/2,
                   fan_hole_cy - fan_hole_w/2, -1])
            rbox(fan_hole_l, fan_hole_w, lid_h+2, r=fan_corner_r);
    }
}

// ── RENDER ──────────────────────────────────────────────────
if      (RENDER=="bottom") bottom();
else if (RENDER=="lid")    lid();
else { bottom(); translate([0,0,box_h]) lid(); }

// ============================================================
//  CALIBRATION GUIDE
//
//  If cutouts need nudging, adjust these centre values:
//
//  Front face (mm from left PCB edge):
//    eth_cx   = 22.75   Ethernet
//    usb_cx   = 41.5    Stacked USB-A
//    hdmi_cx  = 63.25   HDMI
//
//  Short end (mm from front PCB edge):
//    ub_cy    = 20.5    Micro-USB  (16mm from left short edge)
//    c7_cy    = 30.5    C7 power   (7.5mm from right short edge)
//
//  TIP: Add this to the end of the file to print just the
//  end face as a quick alignment test (~5 min print):
//    intersection() { bottom(); cube([wall+2, box_w+5, box_h+5]); }
// ============================================================

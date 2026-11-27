// DIY air purifier — simple printed parts for Bambu Lab A1 mini (180 x 180 mm bed)
// Every part prints flat side down, no supports. PLA, 0.2 mm layers.
// Open in OpenSCAD → Window → Customizer to change values, then F6 + Export STL.
// Measured on the real filter (25.11.2026): opening 145.3 mm, outer 200 mm, bottom closed,
// raised 5 mm collar around the top opening. The plate sits on the collar, the ring goes into the hole.

/* [What to export] */
part = "all"; // [top:Top fan adapter, tray:Bottom tray (Gelid + DC jack), clip:One filter clip, clips:3 filter clips for printing, feet:3 clip-feet for printing (replace the clips), foot:One clip-foot, knob:Knob extender for the Gelid, knobtest:Fit test for the knob extender bore, guard:Finger guard for the top of the fan, all:Preview of all parts]

/* [Filter (Xiaomi 2/3H compatible, 200 x 293 mm)] */
// inner opening of the filter, mm (measured)
filter_inner_d = 145.3;
// gap so the rings slide into the opening
ring_clear = 0.8;
// deeper than the 5 mm collar so the ring holds in the filter body
ring_h = 10;
ring_wall = 1.2;
// thickness of flat plates
plate_t = 1.2;

/* [Top fan adapter (140 mm fan)] */
fan_size = 140;
// plate width: must be bigger than filter_inner_d to cover the opening (fits the 180 mm bed)
top_plate = 160;
// corners are cut to this circle so nothing sticks out past the 200 mm filter
top_round_d = 196;
// hole spacing of 140 mm fans
fan_hole_sp = 124.5;
fan_screw_d = 4.5;
// air opening under the rotor
fan_open_d = 134;

/* [Bottom: square tray under the filter] */
// tray outer side, mm (square; flat walls so the Gelid sits flush and the knob comes out far enough)
// diagonal 120*1.414 = 170 mm, so it stays hidden under the 200 mm filter
tray_d = 120;
// radius of the vertical corners
tray_corner_r = 6;
// inner height: Gelid lies on its side (25 mm) + margin
tray_in_h = 28;
tray_wall = 1.6;
tray_floor = 1.2;

/* [Filter clips (3 per purifier)] */
// measured outer diameter of the filter
filter_outer_d = 200;
// gap between the leg lip and the filter edge (small margin so the filter always drops in)
clip_clear = 1;
clip_w = 12;
clip_arm_t = 3;
clip_lip_h = 10;
clip_lip_t = 2.5;
clip_leg_t = 2;
clip_leg_h = 14;
// slot for the flat tray wall: wall 1.6 + 0.3 = snug fit
clip_slot = 1.9;
// gap on the outer side of the wall (raise to 0.2 if it is too hard to push on)
clip_out_gap = 0.1;
// 3 clip-feet as [wall angle, offset along the wall]. 90 / 270 = side walls, shifted toward the Gelid (+X);
// 180 = DC jack wall, off the jack. No foot on the Gelid wall (0).
feet_at = [[90, -45], [270, 45], [180, 45]];
// default offset, used by the single "foot" export
clip_off = 45;
// gap between the outer tray wall and the foot's upright below the clip, filled with glue
foot_glue_gap = 2;

/* [Clip-feet: clips with a triangle-truss leg to the floor, so the tower does not tip over] */
// Print lying flat (as exported), no supports. They replace the plain clips.
// 3 feet (no foot on the Gelid wall): each reaches foot_reach out from its wall (tray alone: 60 mm),
// so foot_reach must be well over 100 (the filter radius) to help.
foot_reach = 160;
// height of the leg at its tip
foot_tip_h = 6;
// number of triangles along the leg (more = stiffer, a bit more plastic)
foot_panels = 4;
// bar thickness (side view) and depth of the truss
foot_bar = 2.2;
foot_w = 6;
// radius of the outside corners / of the inside corners of the triangle holes
foot_round = 0.8;
foot_fillet = 1;
// radius of the clip's outside corners (keep below clip_leg_t/2)
clip_round = 0.8;
// show clip-feet instead of plain clips in the "all" preview
use_feet = true;
// show the fan plate in the "all" preview
show_top = true;

/* [Gelid FC-MC01 (measured 27.11.2026: 60.3 x 26.5 x 18 mm + 1 mm tape, knob 5.3 mm)] */
// Stuck by its sticky bottom on the OUTSIDE of the +X wall, standing on its long edge on the table,
// knob facing out. Cables come out of its ends.
gelid_l = 60.3;
gelid_w = 26.5;
gelid_t = 19;
gelid_clear = 0.4;
// slots for the Gelid cable, next to each end of the box
cable_w = 6;
// bottom of the slot above the table (the cable leaves the box end at about mid-height, 13 mm)
cable_z = 8;
// knob position, only for the preview: 14 mm from the box end to the far edge of the knob
knob_y = -(60.3/2) + 14 - 5.3/2;
knob_z = 13.25;

/* [Knob extender: cap pushed onto the tiny Gelid knob, big ribbed grip outside the tray] */
// diameter of the Gelid knob (measured 5.3; the crush ribs also take up to ~5.6)
knob_real_d = 5.3;
// how deep the cap goes over the knob, mm (a bit less than the knob's length)
knob_grip_depth = 5;
// extra room in the bore; 6 small inner ribs crush onto the knob for a tight push fit
knob_bore_clear = 0.3;
// wall of the neck around the knob
knob_neck_wall = 1.2;
// grip outside the tray
knob_grip_d = 26;
knob_grip_h = 8;
knob_ribs = 16;

/* [DC jack 5.5/2.1 with screw terminals (36 x 14 x 12 mm)] */
// MEASURE: round nose of the jack + 0.5 mm (hole in the -X wall)
dc_d = 11.5;
// jack centre height above the tray floor
dc_z = 7;

/* [Finger guard on top of the fan] */
// Thin rings + spokes, edge-on to the air. Pegs press into the fan's free top corner holes (the screws
// from below only use the bottom flange). Printed upside down: grille on the bed, pegs up, no supports.
// ring pitch: gap = pitch - line width, keep under ~11 mm so a finger cannot reach the blades
guard_pitch = 12;
guard_line = 1.0;
// height of the grille lines (in the air direction)
guard_h = 2.4;
// first ring radius: small ring over the motor hub (the hub barely moves air, so it costs no flow)
guard_r0 = 14;
// outer ring radius, a multiple of the pitch from guard_r0 (fan opening is ~67)
guard_r1 = 62;
guard_spokes = 6;
// the grille stands this far above the fan frame, clear of the blades
guard_standoff = 2;
// MEASURE if it is loose or too tight: fan corner hole
guard_peg_d = 4.2;
guard_peg_l = 3.5;
guard_pad_d = 10;

/* [Hidden] */
$fn = 128;
e = 0.01;

module ring(od){
  difference(){ cylinder(d=od, h=ring_h); translate([0,0,-e]) cylinder(d=od-2*ring_wall, h=ring_h+2*e); }
}

// Top: plate for the fan (square with round corners) + ring into the filter (print ring up, flip when assembling)
module top(){
  difference(){
    intersection(){
      translate([-top_plate/2,-top_plate/2,0]) cube([top_plate,top_plate,plate_t]);
      translate([0,0,-e]) cylinder(d=top_round_d, h=plate_t+2*e, $fn=256);
    }
    translate([0,0,-e]) cylinder(d=fan_open_d, h=plate_t+2*e);
    for(x=[-1,1],y=[-1,1]) translate([x*fan_hole_sp/2,y*fan_hole_sp/2,-e]) cylinder(d=fan_screw_d,h=plate_t+2*e,$fn=24);
  }
  translate([0,0,plate_t-e]) ring(filter_inner_d - ring_clear);
}

module rsq(side, r, h){ linear_extrude(height=h) offset(r=r) square(side-2*r, center=true); }
// Bottom tray: square open box. The Gelid is stuck on the OUTSIDE of the +X wall, knob facing out;
// its input cable goes in through a slot, the fan plugs straight into its output outside. DC socket in the -X wall.
module tray(){
  H = tray_in_h + tray_floor;
  difference(){
    rsq(tray_d, tray_corner_r, H);
    translate([0,0,tray_floor]) rsq(tray_d-2*tray_wall, max(tray_corner_r-tray_wall,0.5), H);
    // DC socket through the -X wall
    translate([-tray_d/2-1,0,tray_floor+dc_z]) rotate([0,90,0]) cylinder(d=dc_d,h=tray_wall+2,$fn=48);
    // cable slots in the +X wall, one at each end of the Gelid (use the one on its input side)
    for(sy=[-1,1]) translate([tray_d/2-tray_wall-1, sy*(gelid_l/2+cable_w/2+gelid_clear)-cable_w/2, cable_z]) cube([tray_wall+2, cable_w, H]);
  }
}

// where the filter edge is, measured along the wall normal, for a clip clip_off from the wall centre
function lip_x(off=clip_off) = sqrt(pow(filter_outer_d/2,2) - pow(abs(off)-clip_w/2,2)) + clip_clear;
// curved lip of a clip-foot: inner face on the filter circle, so it touches the filter along its whole width
function lip_ri() = filter_outer_d/2 + clip_clear;
function lip_ro() = lip_ri() + clip_lip_t;
// distance (along the wall normal) to the outer lip face at the near / far side of the foot
function arm_x_near(off=clip_off) = sqrt(pow(lip_ro(),2) - pow(abs(off)-clip_w/2,2));
function arm_x_far(off=clip_off)  = sqrt(pow(lip_ro(),2) - pow(abs(off)+clip_w/2,2));
// Filter clip: hooks over the tray wall, filter sits on the arm, lip holds the filter edge.
// Drawn as a side profile (x = distance from centre) and extruded, so it prints lying flat.
module clip_profile(brace=true, lip=true, off=clip_off){
  ro = tray_d/2;                     // outer face of tray wall
  ri = ro - tray_wall;               // inner face
  s0 = ri - (clip_slot - tray_wall); // slot inner edge (extra room is on the inside, where the curve goes)
  s1 = ro + clip_out_gap;
  fr = lip_x(off);
  a  = clip_leg_h; b = a + clip_arm_t;
  xa = arm_x_near(off);
  if (lip) polygon(concat([[s0-clip_leg_t,0],[s0,0],[s0,a],[s1,a],[s1,0],[s1+clip_leg_t,0]], brace ? [[s1+20,a]] : [[s1+clip_leg_t,a]],
           [[fr+clip_lip_t,a],[fr+clip_lip_t,b+clip_lip_h],[fr,b+clip_lip_h],[fr,b],[s0-clip_leg_t,b]]));
  else polygon([[s0-clip_leg_t,0],[s0,0],[s0,a],[s1,a],[s1,0],[s1+clip_leg_t,0],[s1+clip_leg_t,a],[xa,a],[xa,b],[s0-clip_leg_t,b]]);
}
module clip(){ linear_extrude(height=clip_w) clip_profile(); }
// ---- Clip-foot: the clip + a Warren truss (zigzag of triangles) down to the floor and out to foot_reach.
// Side view, x = distance from the centre; z = 0 is the clip's bottom, the floor is at zb.
module bar(p,q,t){ hull(){ translate(p) circle(d=t,$fn=20); translate(q) circle(d=t,$fn=20); } }
module foot_truss(off=clip_off){
  T = tray_in_h + tray_floor; s1 = tray_d/2 + clip_out_gap;
  xl = arm_x_far(off);
  a = clip_leg_h; zb = clip_leg_h - T; h = foot_bar/2; zt = zb + foot_tip_h;
  x0 = s1 + foot_glue_gap + h; x1 = foot_reach - h;
  function ztop(x) = x <= xl ? a - h : a - h + (zt - a)*(x - xl)/(foot_reach - xl);
  n = 2*foot_panels;
  function node(i) = let(x = x0 + (x1 - x0)*i/n) (i % 2 == 0) ? [x, zb + h] : [x, ztop(x)];
  offset(r=foot_round) offset(delta=-foot_round) offset(r=-foot_fillet) offset(delta=foot_fillet) union(){
    bar([x0, a - h], [x0, zb + h], foot_bar);                       // along the tray wall
    bar([x0, zb + h], [x1, zb + h], foot_bar);                      // on the floor
    bar([x0, a - h], [xl, a - h], foot_bar);                        // under the clip arm
    bar([xl, a - h], [x1, zt - h], foot_bar);                       // sloped top
    bar([x1, zb + h], [x1, zt - h], foot_bar);                      // tip
    for (i = [0:n-1]) bar(node(i), node(i+1), foot_bar);            // zigzag = triangles
  }
}
// Local frame of a foot: x = along the wall normal, y = up, z = along the wall (0..clip_w).
// The tray centre is at x = 0, z = fc (the foot's z = 0 edge is clip_off + clip_w/2 from the wall centre).
module foot(off=clip_off){
  fc = off + clip_w/2; a = clip_leg_h; b = a + clip_arm_t;
  // clip without lip; the arm end follows the outer lip circle
  intersection(){
    linear_extrude(height=clip_w) offset(r=clip_round) offset(delta=-clip_round) clip_profile(brace=false, lip=false, off=off);
    translate([0,0,fc]) rotate([-90,0,0]) cylinder(r=lip_ro(), h=200, center=true, $fn=360);
  }
  // curved lip: a slice of a ring around the filter, from the arm up
  intersection(){
    translate([0, a, 0]) cube([200, b - a + clip_lip_h, clip_w]);
    translate([0,0,fc]) rotate([-90,0,0]) difference(){
      cylinder(r=lip_ro(), h=200, center=true, $fn=360);
      cylinder(r=lip_ri(), h=201, center=true, $fn=360);
    }
  }
  linear_extrude(height=foot_w) foot_truss(off);
}
// the 3 clip-feet laid out flat for one A1 mini plate (the first one is the mirror-image hand)
module feet3(){ T = tray_in_h + tray_floor; fh = T + clip_arm_t + clip_lip_h;
  for(i=[0:2]) translate([-(tray_d/2 - tray_wall - clip_slot - clip_leg_t) + 2, i*(fh+4) + (T - clip_leg_h) + 2, 0]) foot(feet_at[i][1]); }
module clips3(){ for(i=[0:2]) translate([0,i*(clip_leg_h+clip_arm_t+clip_lip_h+4),0]) translate([-tray_d/2+clip_leg_t+4,0,0]) clip(); }

// Knob extender. Prints grip side down, bore open at the top, no supports.
module knob_ext(){
  bore = knob_real_d + knob_bore_clear;
  neck = bore + 2*knob_neck_wall;
  difference(){
    union(){
      // ribbed grip
      cylinder(d=knob_grip_d-2, h=knob_grip_h, $fn=96);
      for(i=[0:knob_ribs-1]) rotate([0,0,i*360/knob_ribs]) translate([knob_grip_d/2-1.5,0,0]) cylinder(d=3, h=knob_grip_h, $fn=24);
      // neck that slides over the knob
      translate([0,0,knob_grip_h-e]) cylinder(d=neck, h=knob_grip_depth+e, $fn=64);
    }
    // blind bore from the top
    translate([0,0,knob_grip_h+knob_grip_depth-knob_grip_depth-1]) cylinder(d=bore, h=knob_grip_depth+1+e, $fn=64);
    // pointer groove on the flat face, to see the setting
    translate([0,-0.75,-e]) cube([knob_grip_d/2-1, 1.5, 0.8]);
  }
  // crush ribs inside the bore
  for(i=[0:5]) rotate([0,0,i*60]) translate([bore/2,0,knob_grip_h-1]) cylinder(d=0.8, h=knob_grip_depth+1, $fn=12);
}
// Fit test: short tubes with bores from 6 to 11 mm. Push each onto the knob; the tightest one that
// still goes on is your knob_real_d. Number of dots on each base = position (1 = 6.0 mm ... 11 = 11.0 mm).
module knob_test(){
  for(i=[0:10]){ d = 6 + i*0.5; x = (i%6)*16; y = floor(i/6)*20;
    translate([x,y,0]) difference(){
      union(){ cylinder(d=d+3, h=6, $fn=48); translate([-(d+3)/2,-(d+3)/2-4,0]) cube([d+3,4,1.2]); }
      translate([0,0,1.2]) cylinder(d=d, h=6, $fn=48);
      for(j=[0:i]) translate([-(d+3)/2+1+j*1.2,-(d+3)/2-2.5,0.6]) cube([0.7,1,1]);
    }
  }
}

module guard(){
  sp = fan_hole_sp/2;
  H = guard_h + guard_standoff;
  // rings
  for(r=[guard_r0:guard_pitch:guard_r1]) difference(){ cylinder(r=r+guard_line/2, h=guard_h, $fn=160); translate([0,0,-e]) cylinder(r=r-guard_line/2, h=guard_h+2*e, $fn=160); }
  // spokes from the first ring to the outer ring
  for(i=[0:guard_spokes-1]) rotate([0,0,i*360/guard_spokes+15]) translate([guard_r0, -guard_line/2, 0]) cube([guard_r1-guard_r0, guard_line, guard_h]);
  // arms to the 4 corner pads, pads with pegs (pegs point up as printed, into the fan)
  for(a=[45:90:315]) rotate([0,0,a]) {
    translate([guard_r1-guard_line/2, -guard_line*0.75, 0]) cube([sp*sqrt(2)-guard_r1, guard_line*1.5, guard_h]);
    translate([sp*sqrt(2),0,0]) {
      cylinder(d=guard_pad_d, h=H, $fn=40);
      difference(){
        translate([0,0,H-e]) cylinder(d=guard_peg_d, h=guard_peg_l+e, $fn=32);
        // slit so the peg springs into the hole
        translate([-guard_peg_d/2-1, -0.4, H+0.8]) cube([guard_peg_d+2, 0.8, guard_peg_l]);
      }
      translate([0,0,H+guard_peg_l-e]) cylinder(d1=guard_peg_d, d2=guard_peg_d-1, h=0.6, $fn=32);
    }
  }
}

if (part=="guard") guard();
if (part=="knob") knob_ext();
if (part=="knobtest") knob_test();
if (part=="top")  top();
if (part=="tray") tray();
if (part=="clip") clip();
if (part=="clips") clips3();
if (part=="feet") feet3();
if (part=="foot") foot();
if (part=="all"){
  tray();
  for(f=feet_at) rotate([0,0,f[0]]) translate([0,f[1]+clip_w/2,tray_in_h+tray_floor-clip_leg_h]) rotate([90,0,0]) if (use_feet) foot(f[1]); else clip();
  // Gelid (grey) and knob extender, for checking the fit
  %translate([tray_d/2, -gelid_l/2, 0]) cube([gelid_t, gelid_l, gelid_w]);
  %translate([tray_d/2+gelid_t+3, knob_y, knob_z]) rotate([0,90,0]) knob_ext();
  if (show_top) translate([0,0,tray_in_h+tray_floor+60]) top();
}

// Tray Brush: height-adjustable end carriages for the brushing bar (revision 3: rounded, lighter parts)
// CAD drafted and rendered to STL. Not sliced or printed. Licence: CERN-OHL-P-2.0.
// Two carriages ride on the tray side rails; move the 12 mm bar in 2.5 mm steps (15 mm travel) with an M3 pin and record the hole used.
// Revision 3 (2026-12-18): rail channel, slider channel, pin holes and overall sizes are unchanged;
// checked with parts_check.json.
include <oasis_lib.scad>
part = "all";  // "all" or one of: carriage-left, carriage-right, slider-a, slider-b
// Carriage: softened base and tower, pointed windows in the tower cheeks below the pin columns, a pocket
// under the slider channel and a chamfered channel roof (8 mm bridge instead of 14 mm).
module carriage() {
  difference() {
    union() { rbox_soft(60, 26, 8, 3, top=0.8); translate([18, 4, 0]) rbox_soft(24, 18, 60, 2, top=1.2); }
    translate([-1, 5.6, -1]) cube([62, 14.8, 6]);                 // slides on a 14 mm rail
    translate([23, -1, 14]) cube([14, 30, 40]);                   // slider channel
    translate([0, 30, 0]) rotate([90, 0, 0]) linear_extrude(height=32)   // channel roof, chamfered corners
      polygon([[23, 53], [23, 53.1], [26, 56.7], [34, 56.7], [37, 53.1], [37, 53]]);
    translate([23, 6.4, 7.4]) cube([14, 13.2, 7]);                // pocket under the slider channel
    translate([10, 0, 0]) rotate([90, 0, 90]) linear_extrude(height=40)  // cheek windows, pointed tops
      offset(r=1) offset(delta=-1) polygon([[8, 16], [18, 16], [18, 24], [13, 24 + 5*tan(52)], [8, 24]]);
    for (i=[0:3]) translate([10, 9, 34 + 5*i]) rotate([0,90,0]) cylinder(d=3.2, h=40);      // pin column A
    for (i=[0:2]) translate([10, 17, 36.5 + 5*i]) rotate([0,90,0]) cylinder(d=3.2, h=40);   // column B, 2.5 mm offset
  }
}
// Slider: top edges rounded, bed edge chamfered; bar bore and pin holes unchanged.
module bar_slider() {
  difference() {
    translate([0, 24, 0]) rotate([90, 0, 0]) linear_extrude(height=24)
      hull() { translate([0.6, 0]) square([12.2, eps]); translate([0, 0.6]) square([13.4, 20]); for (x=[3, 10.4]) translate([x, 21]) circle(r=3); }
    for (y=[0, 24]) translate([6.7, y, 0]) rotate([45, 0, 0]) cube([16, 0.85, 0.85], center=true);
    translate([6.7, -1, 9]) rotate([-90,0,0]) cylinder(d=12.3, h=26);
    for (y=[8, 16]) translate([-1, y, 20]) rotate([0,90,0]) cylinder(d=3.2, h=20);
  }
}

mat_scale() if (part == "carriage-left") carriage();
mat_scale() if (part == "carriage-right") carriage();
mat_scale() if (part == "slider-a") bar_slider();
mat_scale() if (part == "slider-b") bar_slider();
mat_scale() if (part == "all") {
  translate([0, 0, 0]) carriage();
  translate([0, 40, 0]) carriage();
  translate([80, 0, 0]) bar_slider();
  translate([80, 40, 0]) bar_slider();
}

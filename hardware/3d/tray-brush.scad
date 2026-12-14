// Tray Brush: height-adjustable end carriages for the brushing bar
// CAD drafted and rendered to STL. Not sliced or printed. Licence: CERN-OHL-P-2.0.
// Two carriages ride on the tray side rails; move the 12 mm bar in 2.5 mm steps (15 mm travel) with an M3 pin and record the hole used.
include <oasis_lib.scad>
part = "all";  // "all" or one of: carriage-left, carriage-right, slider-a, slider-b
module carriage() {
  difference() {
    union() { rbox(60, 26, 8, 3); translate([18, 4, 0]) cube([24, 18, 60]); }
    translate([-1, 5.6, -1]) cube([62, 14.8, 6]);                 // slides on a 14 mm rail
    translate([23, -1, 14]) cube([14, 30, 40]);                   // slider channel
    for (i=[0:3]) translate([10, 9, 34 + 5*i]) rotate([0,90,0]) cylinder(d=3.2, h=40);      // pin column A
    for (i=[0:2]) translate([10, 17, 36.5 + 5*i]) rotate([0,90,0]) cylinder(d=3.2, h=40);   // column B, 2.5 mm offset
  }
}
module bar_slider() {
  difference() {
    cube([13.4, 24, 24]);
    translate([6.7, -1, 9]) rotate([-90,0,0]) cylinder(d=12.3, h=26);
    for (y=[8, 16]) translate([-1, y, 20]) rotate([0,90,0]) cylinder(d=3.2, h=20);
  }
}

if (part == "carriage-left") carriage();
if (part == "carriage-right") carriage();
if (part == "slider-a") bar_slider();
if (part == "slider-b") bar_slider();
if (part == "all") {
  translate([0, 0, 0]) carriage();
  translate([0, 40, 0]) carriage();
  translate([80, 0, 0]) bar_slider();
  translate([80, 40, 0]) bar_slider();
}

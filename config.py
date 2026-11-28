# Virtual canvas resolution (16:9 aspect ratio)
WIDTH, HEIGHT = 800, 450
# Seasonal color palettes for terrain, coniferous forest, and water
SEASONS = {
    "autumn": {"ground": (195, 130, 58), "forest": (38, 88, 48), "water": (65, 130, 175)},
    "winter": {"ground": (235, 242, 248), "forest": (45, 75, 70),  "water": (175, 215, 235)},
    "spring": {"ground": (115, 185, 95), "forest": (60, 130, 65), "water": (70, 155, 210)},
    "summer": {"ground": (85, 165, 75),  "forest": (35, 100, 45), "water": (50, 165, 225)}
}
# Village houses: (x, y, scale, wall_color, roof_color)
HOUSES = [
    (18, 195, 0.80, (225, 232, 238), (75, 85, 100)),
    (82, 195, 0.80, (238, 228, 205), (125, 75, 55)),
    (146, 195, 0.80, (218, 228, 210), (65, 95, 75)),
    (14, 292, 0.84, (238, 225, 215), (90, 70, 85)),
    (86, 292, 0.84, (215, 228, 238), (75, 85, 100)),
    (158, 292, 0.84, (235, 230, 210), (135, 70, 55)),
]
# Woodshed coordinates next to each of the 6 main houses
SHED_COORDS = [(48, 232), (112, 232), (176, 232), (46, 331), (118, 331), (190, 331)]
# Street lantern coordinates along village roads
LANTERNS = [(218, 248), (218, 345), (390, 345), (535, 330), (695, 298)]
# Continuous road loop for snow/leaf sweeping along village paths
JANITOR_ROUTE = [
    (35, 248), (225, 248),
    (225, 345), (35, 345), (110, 345), (110, 365), (110, 345),
    (390, 345), (515, 325), (565, 340),
    (695, 298), (565, 340),
    (615, 360), (565, 395), (195, 395), (565, 395),
    (615, 360), (565, 340), (515, 325), (390, 345), (225, 345),
    (225, 248), (40, 248)
]
# Wood cart delivery route from the eastern cabin to all 6 woodsheds and back
CART_DELIVERY_PATH = [
    (695, 298), (565, 340), (515, 325), (390, 345), (225, 345),
    (225, 248), (165, 248), (100, 248), (35, 248),
    (225, 248), (225, 345), (35, 345), (105, 345), (175, 345),
    (225, 345), (390, 345), (515, 325), (565, 340), (695, 298)
]
# Mapping of CART_DELIVERY_PATH waypoint indices to house woodshed indices (0..5)
DROP_STOPS = {6: 0, 7: 1, 8: 2, 11: 3, 12: 4, 13: 5}
# Spring garden bed pass coordinates (left-to-right and right-to-left rows)
BED_PASSES = [
    (61, 374), (162, 374),
    (162, 383), (61, 383),
    (61, 392), (162, 392),
    (162, 401), (61, 401)
]
# Base villager configurations: cloak color, default patrol route, and lumberjack flag
VILLAGER_SPECS = {
    "walker_1": {"color": (65, 125, 195), "route": [(40, 248), (180, 248), (225, 248), (225, 290), (225, 248)]},
    "walker_2": {"color": (155, 85, 175), "route": [(160, 248), (35, 248)]},
    "skater_1": {"color": (215, 145, 45), "route": [(45, 248), (225, 248), (255, 290), (255, 275), (225, 290), (225, 248)]},
    "decorator": {"color": (65, 165, 155), "route": [(100, 345), (35, 345), (225, 345)]},
    "skater_2": {"color": (185, 75, 75), "route": [(60, 345), (390, 345), (515, 325), (565, 340), (515, 325), (390, 345)]},
    "sculptor": {"color": (85, 110, 200), "route": [(240, 345), (35, 345)]},
    "farmer": {"color": (195, 95, 130), "route": [(320, 400), (565, 395), (620, 360), (565, 340), (620, 360), (565, 395)]},
    "sledder": {"color": (110, 155, 65), "route": [(500, 395), (195, 395)]},
    "janitor": {"color": (220, 110, 60), "route": [(40, 248), (180, 248)]},
    "walker_3": {"color": (70, 155, 95), "route": [(695, 298), (675, 215), (695, 298), (565, 340)]},
    "lumber_1": {"color": (195, 45, 45), "route": [(685, 298), (675, 215)], "lumberjack": True},
    "lumber_2": {"color": (195, 45, 45), "route": [(700, 300), (675, 215)], "lumberjack": True},
    "lumber_3": {"color": (195, 45, 45), "route": [(715, 298), (675, 215)], "lumberjack": True},
    "extra_1": {"color": (95, 160, 120), "route": [(185, 345), (340, 345)]},
    "extra_2": {"color": (180, 125, 70), "route": [(390, 345), (515, 325)]},
    "extra_3": {"color": (130, 95, 185), "route": [(565, 340), (615, 360)]},
    "extra_4": {"color": (75, 145, 175), "route": [(515, 325), (565, 340)]},
    "extra_5": {"color": (205, 90, 90), "route": [(185, 248), (225, 248)]},
}
# Deciduous trees placed in open clearings: (x, y, scale, species)
VILLAGE_TREES = [
    (252, 232, 0.90, "blossom"),  
    (295, 336, 0.95, "maple"),   
    (455, 322, 0.92, "blossom"),  
    (512, 242, 0.88, "oak"),     
    (635, 315, 0.95, "birch"),   
    (38,  428, 1.05, "oak"),     
]
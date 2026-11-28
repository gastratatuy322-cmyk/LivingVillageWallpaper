import pygame
import math
from renderer import (
    draw_garden, draw_gradient_sky, draw_house, draw_lake, draw_layered_tree,
    draw_holiday_tree, draw_hex_plaza, get_sky_colors, draw_stars, draw_mountain,
    draw_snowman, draw_wood_cart, draw_woodshed, draw_winter_decor, draw_lantern,
    draw_bird_feeder_tree, draw_sled_hill, draw_sled, draw_spring_details, draw_ducks,
    draw_fisher_gear, draw_distant_farm, draw_summer_meadow, draw_mushroom_hill,
    draw_autumn_leaves, draw_boat, draw_campfire, draw_leafy_tree
)
from wallpaper_win import attach_to_desktop, toggle_desktop_icons, get_global_mouse, is_vk_pressed
from settings_ui import SettingsMenu
from particles import WeatherSystem
from units import Villager
from seasons import SeasonManager
from config import (
    WIDTH, HEIGHT, SEASONS, VILLAGER_SPECS, HOUSES, LANTERNS, SHED_COORDS, VILLAGE_TREES
)
# Initialize Pygame and get monitor resolution
pygame.init()
info = pygame.display.Info()
MONITOR_W, MONITOR_H = info.current_w, info.current_h
# Create borderless window and embed it behind desktop icons
window = pygame.display.set_mode((MONITOR_W, MONITOR_H), pygame.NOFRAME)
hwnd = pygame.display.get_wm_info()["window"]
attach_to_desktop(hwnd)
# Virtual 800x450 canvas for pixel-art rendering before scaling
screen = pygame.Surface((WIDTH, HEIGHT))
pygame.display.set_caption("Living Village Wallpaper")
clock = pygame.time.Clock()
def lerp_color(c1, c2, t):
    return tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
def draw_scene(colors, time_of_day, season, tick, sm, weather):
    global screen
    top_sky, bot_sky = get_sky_colors(time_of_day)
    is_night = time_of_day < 6.0 or time_of_day > 20.0
    is_winter = season == "winter"
    # Sky, stars, and sun/moon trajectory
    draw_gradient_sky(screen, WIDTH, 230, top_sky, bot_sky)
    if is_night:
        draw_stars(screen, tick)
    sun_x = int((time_of_day / 24.0) * WIDTH)
    sun_y = int(160 - math.sin((time_of_day / 24.0) * math.pi) * 110)
    pygame.draw.circle(screen, (240, 245, 255) if is_night else (255, 255, 90), (sun_x, sun_y), 24)
    # Distant background landmarks and clouds
    draw_mountain(screen, is_winter)
    draw_mushroom_hill(screen, colors["ground"], colors["forest"], is_winter, sm.hill_mushrooms)
    draw_distant_farm(screen, colors["ground"], is_winter, is_night, tick, season)
    weather.update_and_draw_clouds(screen, is_night, is_winter, sm.winter_weather)
    # Layered coniferous background forest
    for i in range(22):
        draw_layered_tree(screen, i * 38 + 5, 222, 0.55, tuple(max(0, c - 15) for c in colors["forest"]), is_winter)
    for i in range(18):
        draw_layered_tree(screen, i * 46 + 18, 225, 0.72, colors["forest"], is_winter)
    for i in range(15):
        draw_layered_tree(screen, i * 56 + 10, 228, 0.88, tuple(min(255, c + 12) for c in colors["forest"]), is_winter)
    # Terrain, hills, and sledding slope
    pygame.draw.rect(screen, colors["ground"], (0, 220, WIDTH, HEIGHT - 220))
    hill_col = tuple(min(255, c + 14) for c in colors["ground"])
    pygame.draw.ellipse(screen, hill_col, (-40, 195, 290, 95))
    pygame.draw.ellipse(screen, hill_col, (615, 200, 230, 85))
    draw_sled_hill(screen, colors["ground"], is_winter)
    # Village dirt paths
    path_color = (155, 165, 180) if is_winter else (185, 160, 125)
    pygame.draw.lines(screen, path_color, False, [(30, 248), (225, 248), (225, 345)], 12)
    pygame.draw.lines(screen, path_color, False, [(30, 345), (390, 345), (515, 325), (565, 340)], 15)
    pygame.draw.lines(screen, path_color, False, [(110, 345), (110, 365)], 11)
    pygame.draw.lines(screen, path_color, False, [(195, 395), (565, 395), (615, 360), (565, 340)], 14)
    pygame.draw.lines(screen, path_color, False, [(565, 340), (695, 298), (675, 215)], 13)
    pygame.draw.line(screen, path_color, (695, 298), (735, 298), 11)
    pygame.draw.line(screen, path_color, (225, 248), (225, 222), 10)
    # Season-specific ground details
    if season == "autumn":
        draw_autumn_leaves(screen, sm.fallen_leaves, sm.leaf_piles, False)
    elif season == "summer":
        active_grass = [(gx, gy) for gx, gy, grown in sm.grass_spots if grown]
        draw_summer_meadow(screen, active_grass, sm.haystacks)
    elif season == "spring":
        draw_spring_details(screen, sm.spring_weather == "rain", sm.harvested_crates)
    if is_winter:
        for cx, cy in sm.cleared_spots:
            pygame.draw.circle(screen, (136, 134, 138), (cx, cy), 4)
            if (cx * 7 + cy * 13) % 5 == 0:
                screen.set_at((cx + (cx % 3) - 1, cy + (cy % 3) - 1), (235, 242, 248))
    # Water, boat, campfire, and plaza elements
    draw_bird_feeder_tree(screen, 375, 232, is_winter, time_of_day, tick)
    draw_lake(screen, 255, 228, 245, 78, colors["water"], is_winter, tick)
    draw_boat(screen, sm.boat_x, sm.boat_y, sm.boat_state, tick, is_winter)
    draw_campfire(screen, 525, 268, tick, is_night, is_winter)
    if season in ("spring", "summer"):
        draw_ducks(screen, tick)
    draw_hex_plaza(screen, 565, 340, 44, is_winter)
    draw_winter_decor(screen, is_winter)
    for lx, ly in LANTERNS:
        draw_lantern(screen, lx, ly, is_night)
    # Holiday tree, snowman, garden beds, and deciduous trees
    draw_holiday_tree(screen, 565, 340, sm.winter_progress, sm.ornaments_placed, is_night, tick)
    draw_snowman(screen, 505, 358, sm.snowman_stage)
    draw_garden(screen, 55, 365, season, sm.plowed_beds, sm.crops)
    for tx, ty, sc, kind in VILLAGE_TREES:
        draw_leafy_tree(screen, tx, ty, sc, season, kind)
    # Village houses and woodsheds
    for hx, hy, sc, w_col, r_col in HOUSES:
        door_x = int(hx + 18 * sc)
        door_y = int(hy + 46 * sc)
        pygame.draw.line(screen, path_color, (door_x, door_y), (door_x, 248 if hy < 250 else 345), 6)
        draw_house(screen, hx, hy, is_night, is_winter, tick, sc, w_col, r_col)
    draw_house(screen, 710, 255, is_night, is_winter, tick, 0.95, (210, 190, 165), (105, 65, 45))
    for i, (sx, sy) in enumerate(SHED_COORDS):
        draw_woodshed(screen, sx, sy, sm.house_wood[i])
# Initialize UI, villagers, weather, and seasonal state manager
ui = SettingsMenu()
villagers = {}
for name, spec in VILLAGER_SPECS.items():
    start_x, start_y = spec["route"][0]
    villagers[name] = Villager(start_x, start_y, spec["color"], list(spec["route"]), is_lumberjack=spec.get("lumberjack", False))
current_season = ui.get_real_season()
cur_colors = dict(SEASONS[current_season])
time_of_day = ui.get_real_time()
tick = 0
running = True
was_mouse_down = False
weather = WeatherSystem(WIDTH, HEIGHT)
sm = SeasonManager()
sm.reset_all(villagers)
scene_cache = pygame.Surface((WIDTH, HEIGHT))
# Main simulation and render loop
gif_frames = []
recording_gif = False
while running:
    # Global hotkeys: F9 toggles settings UI, F10 toggles desktop icons
    if is_vk_pressed(0x78):  # F9 — меню настроек
        ui.visible = not ui.visible
    if is_vk_pressed(0x79):  # F10 — скрыть/показать ярлыки
        toggle_desktop_icons()
    # Global mouse click handling for settings UI
    mx, my, mouse_down = get_global_mouse()
    if mouse_down and not was_mouse_down:
        action = ui.handle_click((mx, my), window.get_size(), (WIDTH, HEIGHT))
        if action == "season_auto":
            ui.auto_season = True
            current_season = ui.get_real_season()
            sm.reset_all(villagers)
        elif action and action.startswith("season_"):
            ui.auto_season = False
            _, new_s = action.split("_")
            if new_s != current_season:
                current_season = new_s
                sm.reset_all(villagers)
        elif action == "time_auto":
            ui.auto_time = True
        elif action == "time_cycle":
            ui.auto_time = False
        elif action == "time_morning":
            ui.auto_time = False
            time_of_day = 7.5
        elif action == "time_day":
            ui.auto_time = False
            time_of_day = 13.0
        elif action == "time_night":
            ui.auto_time = False
            time_of_day = 22.5
        elif action == "fps_30":
            ui.target_fps = 30
        elif action == "fps_60":
            ui.target_fps = 60
        elif action == "toggle_icons":
            toggle_desktop_icons()
        elif action == "close_menu":
            ui.visible = False
    was_mouse_down = mouse_down
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    # Update time of day and automatic seasonal sync
    tick += 1
    if ui.auto_time:
        time_of_day = ui.get_real_time()
    else:
        time_of_day = (time_of_day + 0.005) % 24.0
    if ui.auto_season and tick % 120 == 0:
        real_s = ui.get_real_season()
        if real_s != current_season:
            current_season = real_s
            sm.reset_all(villagers)
    # Smooth color palette transition
    is_night = time_of_day < 6.0 or time_of_day > 20.0
    for key in cur_colors:
        cur_colors[key] = lerp_color(cur_colors[key], SEASONS[current_season][key], 0.04)
    # Update seasonal AI and redraw background cache every 2nd frame for CPU optimization
    sm.update(current_season, villagers, tick, is_night, weather)
    if tick % 2 == 0:
        old_screen = screen
        screen = scene_cache
        draw_scene(cur_colors, time_of_day, current_season, tick, sm, weather)
        screen = old_screen
    screen.blit(scene_cache, (0, 0))
    # Update and render dynamic villagers and props
    for v in villagers.values():
        v.update()
        v.draw(screen, current_season == "winter")
    if sm.cart_state != "chopping" and not sm.cart_hidden:
        draw_wood_cart(screen, sm.cart_x, sm.cart_y, sm.logs_in_cart, sm.cart_cargo, sm.cart_scale)
    # Render active seasonal weather and particle effects
    if current_season == "summer" and is_night:
        weather.update_and_draw_summer_night(screen, tick, 525, 268)
    if current_season == "spring":
        fisher = villagers["extra_2"]
        bobber_offest = 3 if 270 <= sm.fish_timer <= 310 else math.sin(tick * 0.08) * 0.08
        draw_fisher_gear(screen, fisher.x, fisher.y, sm.is_fishing, bobber_offest, sm.caught_fish_timer > 0)
        weather.update_and_draw_spring(screen, tick, sm.spring_weather == "rain")
    if current_season == "winter":
        carrier = villagers["lumber_2"]
        if 0.18 <= sm.winter_progress < 0.35 and not carrier.hidden:
            cx, cy = int(carrier.x), int(carrier.y - 24)
            pygame.draw.polygon(screen, (28, 95, 52), [(cx - 28, cy), (cx + 28, cy - 8), (cx + 28, cy + 8)])
        sledder = villagers["sledder"]
        sx = sledder.x + 14 if sm.sled_state == "walking_up" else sledder.x
        sy = sledder.y if sm.sled_state == "walking_up" else sledder.y + 1
        draw_sled(screen, sx, sy, sm.sled_state == "sliding")
        weather.update_and_draw_snow(screen, tick, sm.winter_weather)
    if current_season == "autumn":
        weather.update_and_draw_autumn(screen, tick, sm.autumn_weather)
    # Rendering the settings interface and displaying the frame on the screen
    ui.draw(screen, current_season, time_of_day)
    scaled_surf = pygame.transform.scale(screen, window.get_size())
    window.blit(scaled_surf, (0, 0))
    pygame.display.flip()
    clock.tick(ui.target_fps)

pygame.quit()
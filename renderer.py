import pygame
import math 
def draw_gradient_sky(screen, width, height, top_color, bottom_color):
    for y in range(0, height, 4):
        ratio = y / height
        r = int(top_color[0] + (bottom_color[0] - top_color[0]) * ratio)
        g = int(top_color[1] + (bottom_color[1] - top_color[1]) * ratio)
        b = int(top_color[2] + (bottom_color[2] - top_color[2]) * ratio)
        pygame.draw.rect(screen, (r, g, b), (0, y, width, 4))
def get_sky_colors(time_of_day):
    if 5.0 <= time_of_day < 8.0:
        return (55, 85, 145), (245, 165, 125)
    elif 8.0 <= time_of_day < 17.0:
        return (65, 145, 225), (175, 220, 248)
    elif 17.0 <= time_of_day < 20.5:
        return (60, 45, 110), (245, 125, 75)
    else:
        return (12, 18, 42), (32, 48, 88)
def draw_stars(screen, tick):
    stars = [(40, 35), (110, 65), (180, 25), (240, 80), (310, 40), (390, 20), (460, 70), (530, 30), (610, 55), (690, 25),
            (750, 75), (85, 115), (210, 120), (495, 110), (720, 125)]
    for idx, (sx, sy) in enumerate(stars):
        brightness = 180 + int(70 * math.sin(tick * 0.05 + idx))
        pygame.draw.circle(screen, (brightness, brightness, 255), (sx, sy), 2 if idx % 3 == 0 else 1)
def draw_mountain(screen, is_winter):
    left_slope = (115, 130, 165) if not is_winter else (165, 180, 205)
    right_slope = (85, 100, 135) if not is_winter else (130, 145, 175)
    pygame.draw.polygon(screen, left_slope, [(210, 255), (415, 55), (415, 225)])
    pygame.draw.polygon(screen, right_slope, [(415, 55), (630, 225), (415, 225)])
    pygame.draw.polygon(screen, (240, 246, 255), [(415, 55), (364, 97), (390, 107), (415, 92), (440, 107), (468, 97)])
def draw_layered_tree(screen, x, y, scale, base_color, is_winter):
    pygame.draw.rect(screen, (85, 55, 35), (x - 3 * scale, y - 10 * scale, 6 * scale, 12 * scale))
    shadow_color = tuple(max(0, c - 25) for c in base_color)
    for tier in range(3):
        ty = y - (10 + tier * 16) * scale
        w = (26 - tier * 5) * scale
        h = 24 * scale
        pygame.draw.polygon(screen, base_color, [(x, ty - h), (x - w, ty), (x, ty)])
        pygame.draw.polygon(screen, shadow_color, [(x, ty - h), (x, ty), (x + w, ty)])
        if is_winter:
            pygame.draw.polygon(screen, (240, 248, 255), [(x, ty - h), (x - w * 0.45, ty -h * 0.45), 
                                                          (x + w * 0.45, ty - h * 0.45)])
def draw_house(screen, x, y, is_night, is_winter, tick, scale=1.0, wall_color=(230, 225, 210), roof_tint=(75, 85, 100)):
    w, h = int(68 * scale), int(46 * scale)
    roof_h = int(28 * scale)
    pygame.draw.rect(screen, (130, 75, 60), (x + int(48 * scale), y - roof_h + 2, int(9 * scale), int(18 * scale)))
    for i in range(3):
        dy = ((tick * 0.6 + i * 14) % 40) * scale
        dx = math.sin((tick * 0.05) + i) * 4 * scale
        pygame.draw.circle(screen, (220, 225, 235), (int(x + 52 * scale + dx), int(y - roof_h - dy)), 
                                                            max(2, int((3.5 + dy * 0.08) * scale)))
    pygame.draw.rect(screen, wall_color, (x, y, w, h))
    line_col = tuple(max(0, c - 18) for c in wall_color)
    for row_y in range(y + 6, y + h, max(4, int(7 * scale))):
        pygame.draw.line(screen, line_col, (x, row_y), (x + w, row_y), 1)
    roof_col = (240, 246, 252) if is_winter else roof_tint
    pygame.draw.polygon(screen, roof_col, [(x - 5, y), (x + w // 2, y - roof_h), (x + w + 5, y)])
    pygame.draw.lines(screen, (245, 245, 245), False, [(x - 5, y), (x + w // 2, y - roof_h), (x + w + 5, y)], 2)
    win_col = (255, 240, 110) if is_night else (70, 110, 145)
    pygame.draw.circle(screen, win_col, (x + w // 2, y - int(11 * scale)), max(2, int(4 * scale)))
    door_w, door_h = int(13 * scale), int(24 * scale)
    pygame.draw.rect(screen, (115, 70, 45), (x + int(12 * scale), y + h - door_h, door_w, door_h))
    pygame.draw.rect(screen, (200, 195, 185), (x + int(9 * scale), y + h - 2, door_w + 6, 4))
    win_w, win_h = int(20 * scale), int(16 * scale)
    pygame.draw.rect(screen, win_col, (x + int(36 * scale), y + int(15 * scale), win_w, win_h))
    pygame.draw.rect(screen, (245, 245, 245), (x + int(36 * scale), y + int(15 * scale), win_w, win_h), 
                                                                                    max(1, int(2 * scale)))
    if is_winter:
        pygame.draw.ellipse(screen, (245, 250, 255), (x - 4, y + h - 3, w + 8, 7))
def draw_hex_plaza(screen, cx, cy, radius, is_winter):
    plaza_color = (205, 212, 220) if is_winter else (195, 178, 150)
    border_color = (150, 160, 170) if is_winter else (145, 130, 150)
    points = []
    for i in range(6):
        angle = math.radians(60 * i)
        px = cx + int(radius * math.cos(angle))
        py = cy + int(radius * 0.65 * math.sin(angle))
        points.append((px, py))
    pygame.draw.polygon(screen, plaza_color, points)
    pygame.draw.polygon(screen, border_color, points, 3)
def draw_lake(screen, x, y, w, h, water_color, is_winter, tick):
    shore_color = (210, 220, 230) if is_winter else (195, 175, 130)
    pygame.draw.ellipse(screen, shore_color, (x - 6, y - 4, w + 12, h + 8))
    pygame.draw.ellipse(screen, water_color, (x, y, w, h))
    for i in range(3):
        bx = x + 45 + i * 55 + int(math.sin(tick * 0.03 + i) * 8)
        by = y + 25 + (i % 2) * 32
        pygame.draw.line(screen, (235, 248, 255), (bx, by), (bx + 24, by), 2)
def draw_garden(screen, x, y, season, plowed_beds=0, crops=None):
    pygame.draw.rect(screen, (125, 82, 48), (x, y, 112, 44), 2)
    bed_ys = [y + 7, y + 16, y + 25, y + 34]
    for row, by in enumerate(bed_ys):
        # The color of the earth: dark, plowed soil in spring and summer
        if (season == "spring" and row < plowed_beds) or season in ("summer", "autumn"):
            soil_col = (82, 54, 34)
        else:
            soil_col = (115, 82, 54)
        pygame.draw.rect(screen, soil_col, (x + 6, by, 100, 5))
        if season == "autumn":
            for col in range(0, 9, 2):
                sx = x + 14 + col * 11
                pygame.draw.circle(screen, (55, 115, 45), (sx - 2, by + 1), 2)
                pygame.draw.circle(screen, (235, 115, 25), (sx + 1, by + 2), 3)
            continue
        if not crops or season == "winter":
            continue
        # We draw 9 planting holes in the current garden bed (each with its own random stage from 0 to 3!)
        for col in range(9):
            stage = crops[row][col]
            if stage <= 0:
                continue
            sx = x + 12 + col * 11
            if stage == 1:
                # Stage 1: a small, pale-green sprout for all crops
                pygame.draw.line(screen, (85, 195, 70), (sx, by + 2), (sx - 2, by - 1), 1)
                pygame.draw.line(screen, (105, 215, 85), (sx, by + 2), (sx + 2, by - 1), 1)
            elif stage == 2:
                # Stage 2: a lush, green, medium-sized bush
                pygame.draw.circle(screen, (55, 155, 50), (sx, by + 1), 3)
                pygame.draw.circle(screen, (80, 185, 65), (sx - 1, by), 2)
            elif stage == 3:
                # Stage 3: mature harvest (each garden bed has its own crop!)
                if row == 0:    # Garden bed 1: Carrots (green tops + orange tip)
                    pygame.draw.circle(screen, (235, 120, 30), (sx, by + 2), 2)
                    pygame.draw.line(screen, (50, 165, 55), (sx, by + 1), (sx - 2, by - 3), 2)
                    pygame.draw.line(screen, (65, 185, 65), (sx, by + 1), (sx + 2, by - 3), 2)
                elif row == 1:  # Garden bed 2: Cabbage (large, light-green head)
                    pygame.draw.circle(screen, (60, 145, 55), (sx, by + 1), 4)
                    pygame.draw.circle(screen, (130, 210, 110), (sx, by + 1), 2)
                elif row == 2:  # Garden bed 3: Tomatoes (tall plant with red fruits)
                    pygame.draw.circle(screen, (45, 135, 45), (sx, by), 4)
                    pygame.draw.circle(screen, (225, 45, 45), (sx - 2, by + 1), 1)
                    pygame.draw.circle(screen, (235, 55, 55), (sx + 2, by - 1), 1)
                elif row == 3:  # Garden bed 4: Pumpkin (green leaf and orange fruit)
                    pygame.draw.circle(screen, (55, 140, 45), (sx - 2, by + 1), 3)
                    pygame.draw.circle(screen, (230, 115, 25), (sx + 1, by + 2), 3)
def draw_holiday_tree(screen, x, y, progress, ornaments_placed, is_night, tick):
    if progress < 0.35:
        return
    draw_layered_tree(screen, x, y, 1.5, (28, 95, 52), False)
    ornaments = [
        (x - 16, y - 18), (x + 15, y - 20), (x, y - 25),
        (x - 12, y - 38), (x + 11, y - 40), (x - 2, y - 45),
        (x - 7, y - 56), (x + 7, y - 58), (x, y - 65)
    ]
    colors = [(235, 55, 55), (255, 205, 50), (65, 165, 245)]
    for i in range(min(ornaments_placed, len(ornaments))):
        ox, oy = ornaments[i]
        color = colors[(i + (tick // 25 if ornaments_placed >= 9 else 0)) % 3]
        pygame.draw.circle(screen, color, (ox, oy), 3)
    if ornaments_placed >= 9:
        star_y = int(y - 84)
        pygame.draw.polygon(screen, (255, 255, 65), [(x, star_y - 7), (x - 5, star_y + 4), 
                                                    (x + 6, star_y - 2), (x - 6, star_y - 2), (x + 5, star_y + 4)])

def draw_snowman(screen, x, y, stage):
    if stage < 1:
        return
    pygame.draw.circle(screen, (242, 247, 255), (x, y - 10), 12)
    pygame.draw.circle(screen, (195, 210, 225), (x, y - 10), 12, 1)
    if stage >= 2:
        pygame.draw.circle(screen, (245, 250, 255), (x, y - 26), 9)
        pygame.draw.circle(screen, (195, 210, 255), (x, y - 26), 9, 1)
        pygame.draw.line(screen, (105, 68, 38), (x - 8, y - 27), (x - 18, y - 34), 2)
        pygame.draw.line(screen, (105, 68, 38), (x + 8, y - 27), (x + 18, y - 34), 2)
    if stage >= 3:
        pygame.draw.circle(screen, (248, 252, 255), (x, y - 39), 6)
        pygame.draw.circle(screen, (30, 30, 35), (x - 2, y - 40), 1)
        pygame.draw.circle(screen, (30, 30, 35), (x + 2, y - 40), 1)
        pygame.draw.polygon(screen, (245, 125, 30), [(x, y - 38), (x + 7, y - 37), (x, y - 36)])
        pygame.draw.polygon(screen, (150, 55, 55), [(x - 5, y - 44), (x + 5, y - 44), (x + 4, y - 51), (x - 4, y - 51)])
def draw_wood_cart(screen, x, y, logs_count=0, cargo="wood", scale=1.0):
    ix, iy = int(x), int(y)
    s = scale
    if logs_count > 0:
        if cargo == "hay":
            pygame.draw.ellipse(screen, (205, 165, 55), (ix - int(13*s), iy - int(19*s), int(26*s), int(13*s)))
            pygame.draw.ellipse(screen, (235, 195, 75), (ix - int(11*s), iy - int(18*s), int(22*s), int(9*s)))
        else:
            log_positions = [(-8, -11), (0, -11), (8, -11), (-4, -16), (4, -16), (0, -21)]
            for bx, by in log_positions[:max(0, min(6, logs_count))]:
                pygame.draw.circle(screen, (135, 85, 45), (ix + int(bx*s), iy + int(by*s)), max(1, int(4*s)))
                pygame.draw.circle(screen, (195, 150, 95), (ix + int(bx*s), iy + int(by*s)), max(1, int(2*s)))
    pygame.draw.rect(screen, (110, 68, 38), (ix - int(14*s), iy - int(9*s), max(4, int(28*s)), max(2, int(7*s))))
    pygame.draw.line(screen, (95, 58, 32), (ix - int(14*s), iy - int(6*s)), (ix - int(24*s), iy - int(6*s)), max(1, int(2*s)))
    for wx in (ix - int(8*s), ix + int(8*s)):
        pygame.draw.circle(screen, (75, 48, 28), (wx, iy - max(1, int(2*s))), max(2, int(5*s)))
def draw_wood_pile(screen, x, y, count):
    offsets = [(0, 0), (7, 0), (14, 0), (3, -5), (10, -5)]
    for i in range(min(count, len(offsets))):
        ox, oy = offsets[i]
        pygame.draw.circle(screen, (135, 85, 45), (x + ox, y + oy), 4)
        pygame.draw.circle(screen, (195, 150, 95), (x + ox, y + oy), 2)
def draw_woodshed(screen, x, y, count):
    pygame.draw.rect(screen, (95, 58, 32), (x, y - 14, 22, 14), 2)
    pygame.draw.line(screen, (75, 45, 25), (x - 2, y - 14), (x + 24, y - 14), 2)
    slots = [(x + 5, y - 4), (x + 11, y - 4), (x + 17, y - 4), (x + 8, y - 10), (x + 14, y - 10)]
    for i in range(max(0, min(5, count))):
        lx, ly = slots[i]
        pygame.draw.circle(screen, (135, 85, 45), (lx, ly), 3)
        pygame.draw.circle(screen, (205, 160, 105), (lx, ly), 1)
def draw_winter_decor(screen, is_winter):
    pygame.draw.rect(screen, (95, 58, 32), (355, 312, 34, 4))
    pygame.draw.line(screen, (75, 45, 25), (359, 316), (359, 322), 2)
    pygame.draw.line(screen, (75, 45, 25), (385, 316), (385, 322), 2)
    if is_winter:
        pygame.draw.line(screen, (245, 250, 255), (356, 311), (388, 311), 2)
    for rx, ry in [(255, 365), (455, 315), (635, 395)]:
        pygame.draw.ellipse(screen, (115, 122, 132), (rx, ry, 18, 11))
        if is_winter:
            pygame.draw.ellipse(screen, (242, 248, 255), (rx + 1, ry - 1, 16, 6))
    for bx, by in [(290, 385), (445, 375), (645, 255)]:
        bush_col = (225, 236, 245) if is_winter else (55, 115, 55)
        pygame.draw.circle(screen, bush_col, (bx, by), 8)
        pygame.draw.circle(screen, bush_col, (bx + 8, by + 2), 6)
        if is_winter:
            for jx, jy in [(bx - 2, by - 2), (bx + 3, by + 1), (bx + 8, by - 1)]:
                pygame.draw.circle(screen, (215, 40, 45), (jx, jy), 1)
def draw_lantern(screen, x, y, is_night):
    pygame.draw.line(screen, (75, 48, 28), (x, y), (x, y - 26), 2)
    pygame.draw.line(screen, (75, 48, 28), (x, y - 24), (x + 6, y - 24), 2)
    bulb_col = (255, 245, 130) if is_night else (160, 175, 190)
    pygame.draw.rect(screen, bulb_col, (x + 4, y - 23, 5, 6))
    if is_night:
        pygame.draw.rect(screen, (255, 255, 210), (x + 5, y - 22, 3, 4))  
    pygame.draw.polygon(screen, (45, 45, 50), [(x + 3, y - 23), (x + 10, y - 23), (x + 6, y - 26)])
def draw_night_lighting(screen, width, height, time_of_day, lanterns, windows):
    if 7.0 <= time_of_day <= 19.0:
        return
    if time_of_day > 19.0:
        darkness = min(195, int((time_of_day - 19.0) * 80))
    elif time_of_day < 5.0:
        darkness = 195
    else:
        darkness = max(0, int((7.0 - time_of_day) * 97))
    if darkness <= 0:
        return
    night_surf = pygame.Surface((width, height), pygame.SRCALPHA)
    night_surf.fill((6, 10, 28, darkness))
    screen.blit(night_surf, (0, 0), special_flags=pygame.BLEND_RGBA_ADD)
def draw_bird_feeder_tree(screen, x, y, is_winter, time_of_day, tick):
    pygame.draw.line(screen, (95, 65, 42), (x, y), (x, y - 34), 5)
    pygame.draw.line(screen, (95, 65, 42), (x, y - 22), (x - 16, y - 36), 3)
    pygame.draw.line(screen, (95, 65, 42), (x, y - 24), (x + 18, y - 35), 3)
    if is_winter:
        crown_col = (228, 238, 248)
    elif not is_winter and time_of_day >= 0:
        crown_col = (65, 130, 58)
    for cx, cy, r in [(x, y - 42, 16), (x - 14, y - 36, 12), (x + 15, y - 36, 12), (x - 7, y - 48, 11), (x + 8, y - 48, 11)]:
        pygame.draw.circle(screen, crown_col, (cx, cy), r)
    fx, fy = x + 16, y - 26
    pygame.draw.line(screen, (70, 45, 25), (fx, fy - 9), (fx, fy - 2), 1)
    pygame.draw.polygon(screen, (130, 80, 45), [(fx - 7, fy), (fx, fy - 5), (fx + 7, fy)])
    pygame.draw.rect(screen, (115, 70, 40), (fx - 6, fy + 5, 12, 2))
    if is_winter:
        pygame.draw.line(screen, (245, 250, 255), (fx - 7, fy), (fx, fy - 5), 2)
    if not is_winter or time_of_day < 7.0 or time_of_day > 20.2:
        return
    if time_of_day < 8.2:
        fly_t = max(0.0, (8.2 - time_of_day) / 1.2)
    elif time_of_day > 19.0:
        fly_t = min(1.0, (time_of_day - 19.0) / 1.2)  
    else:
        fly_t = 0.0 
    birds = [
        (fx - 2, fy + 4, -90, -140, (220, 50, 50), 0),     
        (fx + 10, fy - 12, 110, -130, (225, 55, 55), 18), 
        (x - 16, y - 38, -120, -120, (235, 200, 45), 35)   
    ]
    for idx, (tx, ty, off_x, off_y, breast_col, phase) in enumerate(birds):
        if fly_t > 0.0:
            bx = int(tx + off_x * fly_t)
            by = int(ty + off_y * fly_t - math.sin(fly_t * math.pi) * 20)
            wing = int(math.sin(tick * 0.45 + idx) * 4)
            pygame.draw.ellipse(screen, (45, 50, 60), (bx - 3, by - 2, 6, 4))
            pygame.draw.circle(screen, breast_col, (bx + 1, by), 2)
            pygame.draw.line(screen, (45, 50, 60), (bx, by), (bx - 2, by - 4 + wing), 2)  
        else:
            hop = -2 if ((tick + phase) % 45) < 8 else 0
            peck = 1 if ((tick + phase) % 30) < 6 else 0
            py = ty + hop + peck
            pygame.draw.ellipse(screen, (45, 50, 60), (tx - 3, py - 2, 6, 4))
            pygame.draw.circle(screen, breast_col, (tx + 1, py), 2)
            pygame.draw.line(screen, (30, 30, 35), (tx - 3, py), (tx - 6, py - 1), 1)
def draw_sled_hill(screen, ground_color, is_winter):
    hill_col = tuple(min(225, c + 12) for c in ground_color)
    shadow_col = tuple(max(0, c - 14) for c in ground_color)
    pygame.draw.ellipse(screen, shadow_col, (625, 352, 210, 125))
    pygame.draw.ellipse(screen, hill_col, (632, 348, 205, 120))
def draw_sled(screen, x, y, sliding=False):
    ix, iy = int(x), int(y)
    pygame.draw.line(screen, (150, 160, 175), (ix - 10, iy), (ix + 8, iy), 2)
    pygame.draw.arc(screen, (150, 160, 175), (ix - 14, iy - 5, 8, 6), 1.5, 4.7, 2)
    pygame.draw.rect(screen, (145, 85, 45), (ix - 8, iy - 4, 15, 3))
    if sliding:
        pygame.draw.circle(screen, (245, 250, 255), (ix + 11, iy - 2), 2)
        pygame.draw.circle(screen, (245, 250, 255), (ix + 15, iy - 5), 1)
def draw_spring_details(screen, is_raining, harvested_crates):
    flowers = [
        (275, 378, (255, 235, 80)), (310, 392, (245, 248, 255)), (415, 365, (255, 235, 80)),
        (465, 385, (245, 248, 255)), (530, 370, (255, 235, 80)), (625, 378, (245, 248, 255))
    ]
    for fx, fy, fcol in flowers:
        pygame.draw.circle(screen, (60, 145, 55), (fx, fy + 2), 2)
        pygame.draw.circle(screen, fcol, (fx, fy), 2)
        if is_raining:
            for px, py in [(140, 248), (225, 310), (340, 345), (480, 330), (540, 395)]:
                pygame.draw.ellipse(screen, (95, 155, 210), (px - 8, py - 2, 16, 5))
                pygame.draw.ellipse(screen, (145, 195, 240), (px - 5, py - 1, 8, 2))
    crate_positions = [(174, 398), (186, 398), (174, 388), (186, 388)]
    for i in range(min(4, harvested_crates)):
        cx, cy = crate_positions[i]
        pygame.draw.rect(screen, (145, 95, 50), (cx, cy, 10, 8))
        pygame.draw.rect(screen, (95, 60, 30), (cx, cy, 10, 8), 1)
        pygame.draw.circle(screen, (235, 115, 35), (cx + 5, cy + 2), 2)
def draw_ducks(screen, tick):
    for i in range(3):
        t = tick * 0.012 - i * 0.22
        dx = int(377 + math.cos(t) * 65)
        dy = int(266 + math.sin(t) * 18)
        facing = -1 if math.sin(t) > 0 else 1
        pygame.draw.arc(screen, (140, 205, 245), (dx - 8, dy - 1, 16, 6), 0, math.pi, 1)
        if i == 0:
            pygame.draw.ellipse(screen, (130, 85, 50), (dx - 5, dy - 3, 10, 6))
            pygame.draw.circle(screen, (45, 115, 65), (dx + 4 * facing, dy - 4), 3)
            pygame.draw.line(screen, (235, 165, 40), (dx + 6 * facing, dy - 4), (dx + 9 * facing, dy - 3), 2)
        else:
            pygame.draw.circle(screen, (245, 215, 65), (dx, dy - 1), 3)
            pygame.draw.circle(screen, (245, 215, 65), (dx + 2 * facing, dy - 3), 2)
def draw_fisher_gear(screen, fisher_x, fisher_y, is_fishing, bobber_y_offest, caught_fish):
    fx, fy = int(fisher_x), int(fisher_y)
    if is_fishing:
        pygame.draw.rect(screen, (115, 75, 45), (fx + 8, fy - 4, 6, 6))
        tip_x, tip_y = fx - 12, fy - 24
        bobber_x, bobber_y = 355, int(282 + bobber_y_offest)
        pygame.draw.line(screen, (120, 75, 38), (fx - 2, fy - 10), (tip_x, tip_y), 2)
        pygame.draw.line(screen, (215, 230, 240), (tip_x, tip_y), (bobber_x, bobber_y), 1)
        pygame.draw.circle(screen, (230, 50, 50), (bobber_x, bobber_y - 1), 2)
        pygame.draw.circle(screen, (245, 245, 245), (bobber_x, bobber_y + 1), 2)
        if bobber_y_offest > 1:
            pygame.draw.ellipse(screen, (165, 215, 250), (bobber_x - 6, bobber_y - 2, 12, 4), 1)
        if caught_fish:
            pygame.draw.ellipse(screen, (180, 210, 230), (tip_x - 3, tip_y + 6, 6, 3))
def draw_distant_farm(screen, ground_color, is_winter, is_night, tick, season="autumn"):
 # A smooth, gently sloping hill (drawn as a polygon following a smooth curve, without any sharp, oval-like shapes)
    hill_main = tuple(max(0, c - 8) for c in ground_color)
    hill_light = tuple(min(255, c + 10) for c in ground_color)
    # Строим плавный профиль холма от x=310 до x=800
    pts_shadow = [(310, 225)]
    pts_main = [(325, 225)]
    for x in range(310, 805, 10):
        # A smooth bell-shaped curve (a peak near x=540, with smooth, gently sloping sides)
        t = (x - 545) / 145.0
        height = 108 * math.exp(-0.5 * t * t)
        pts_shadow.append((x, int(222 - height)))
        pts_main.append((x + 8, int(224 - height * 0.96)))
    pts_shadow.append((800, 225))
    pts_main.append((800, 225))
    pygame.draw.polygon(screen, hill_main, pts_shadow)
    pygame.draw.polygon(screen, hill_light, pts_main)
    bx, by = 575, 110
    wall_col = (150, 55, 55) if is_winter else (165, 58, 52)
    roof_col = (242, 247, 252) if is_winter else (85, 55, 42)
    pygame.draw.rect(screen, wall_col, (bx, by + 10, 34, 20))
    pygame.draw.polygon(screen, roof_col, [(bx - 3, by + 10), (bx + 17, by - 1), (bx + 37, by + 10)])
    # Gate and attic window
    pygame.draw.rect(screen, (110, 40, 36), (bx + 11, by + 16, 12, 14))
    pygame.draw.line(screen, (235, 235, 235), (bx + 11, by + 16), (bx + 23, by + 30), 1)
    pygame.draw.line(screen, (235, 235, 235), (bx + 23, by + 16), (bx + 11, by + 30), 1)
    win_col = (255, 235, 115) if is_night else (55, 45, 45)
    pygame.draw.rect(screen, win_col, (bx + 15, by + 4, 4, 4))
    # A haystack next to the barn
    hay_col = (235, 242, 248) if is_winter else (218, 180, 75)
    pygame.draw.ellipse(screen, (195, 155, 55), (bx + 38, by + 18, 16, 12))
    pygame.draw.ellipse(screen, hay_col, (bx + 39, by + 17, 14, 9))
    # Rear fence of the enclosure (y=142)
    fence_col = (115, 78, 48)
    pygame.draw.line(screen, fence_col, (430, 142), (572, 142), 1)
    road_col = (145, 155, 170) if is_winter else (175, 150, 118)
    pygame.draw.lines(screen, road_col, False, [(695, 224), (665, 188), (625, 162), (592, 140)], 4)
    pygame.draw.lines(screen, road_col, False, [(695, 224), (665, 188)], 7)
    for fx in range(430, 575, 14):
        pygame.draw.line(screen, fence_col, (fx, 139), (fx, 146), 2)
    # Animals in the pasture (y=146..156)
    if not is_night and season in ("spring", "summer"):
        cows = [(455, 150, 0), (508, 154, 40)]
        for cx_base, cy_base, phase in cows:
            cx = int(cx_base + math.sin(tick * 0.008 + phase) * 14)
            graze = 3 if ((tick + phase) % 120) < 45 else 0  # Наклоняет голову к траве
            for lx in (-5, -2, 3, 6):
                pygame.draw.line(screen, (50, 45, 45), (cx + lx, cy_base + 2), (cx + lx, cy_base + 7), 1)
            pygame.draw.line(screen, (90, 85, 85), (cx - 7, cy_base - 3), (cx - 10, cy_base + 2), 1)
            # A rectangular-yet-rounded body and black cow-like spots
            pygame.draw.rect(screen, (245, 245, 245), (cx - 7, cy_base - 5, 14, 8), border_radius=2)
            pygame.draw.circle(screen, (35, 35, 40), (cx - 3, cy_base - 2), 2)
            pygame.draw.circle(screen, (35, 35, 40), (cx + 2, cy_base - 1), 2)
            # Head, little horns, and a pink muzzle on the right
            hx, hy = cx + 8, cy_base - 4 + graze
            pygame.draw.rect(screen, (240, 240, 240), (hx - 2, hy - 2, 6, 5), border_radius=1)
            pygame.draw.rect(screen, (235, 165, 175), (hx + 2, hy, 3, 3))           # Розовый носик
            pygame.draw.line(screen, (215, 195, 150), (hx - 1, hy - 2), (hx - 2, hy - 5), 1)  # Рог 1
            pygame.draw.line(screen, (215, 195, 150), (hx + 2, hy - 2), (hx + 3, hy - 5), 1)  # Рог 2
        sheep = [(480, 146, 15), (528, 148, 55), (545, 154, 85)]
        for sx_base, sy_base, phase in sheep:
            sx = int(sx_base + math.cos(tick * 0.01 + phase) * 10)
            pygame.draw.circle(screen, (248, 248, 250), (sx, sy_base), 4)
            pygame.draw.circle(screen, (248, 248, 250), (sx - 3, sy_base + 1), 3)
            pygame.draw.circle(screen, (55, 55, 60), (sx + 4, sy_base), 2)
        chickens = [(560, 144, (245, 245, 245), 0), (572, 148, (215, 130, 55), 12), (585, 146, (245, 245, 245), 25)]
        for kx_base, ky_base, kcol, phase in chickens:
            kx = int(kx_base + math.sin(tick * 0.02 + phase) * 6)
            peck = 1 if ((tick + phase) % 24) < 6 else 0
            pygame.draw.circle(screen, kcol, (kx, ky_base + peck), 2)
            pygame.draw.line(screen, (225, 65, 50), (kx + 2, ky_base - 1 + peck), (kx + 3, ky_base - 1 + peck), 1)
    # Front line of the enclosure (y=160)
    pygame.draw.line(screen, fence_col, (430, 160), (615, 160), 1)
    pygame.draw.line(screen, fence_col, (430, 142), (430, 160), 2)
    pygame.draw.line(screen, fence_col, (615, 142), (615, 160), 2)
    for fx in range(430, 616, 14):
        pygame.draw.line(screen, fence_col, (fx, 157), (fx, 164), 2)
def draw_summer_meadow(screen, tall_grass, haystacks):
    for gx, gy in tall_grass:
        pygame.draw.line(screen, (135, 175, 55), (gx, gy), (gx - 2, gy - 6), 1)
        pygame.draw.line(screen, (175, 195, 65), (gx, gy), (gx + 2, gy - 7), 1)
    for hx, hy in haystacks:
        pygame.draw.ellipse(screen, (195, 155, 50), (hx - 11, hy - 10, 22, 13))
        pygame.draw.ellipse(screen, (235, 195, 75), (hx - 9, hy - 11, 18, 9))
def draw_mushroom_hill(screen, ground_color, forest_color, is_winter, mushrooms):
    # A smooth, gently sloping hill behind the houses on the left
    hill_main = tuple(max(0, c - 10) for c in ground_color)
    hill_light = tuple(min(255, c + 8) for c in ground_color)
    pts_shadow = [(0, 225)]
    pts_main = [(0, 225)]
    for x in range(0, 330, 10):
        t = (x - 125) / 115.0
        height = 76 * math.exp(-0.5 * t * t)
        pts_shadow.append((x, int(222 - height)))
        pts_main.append((x, int(224 - height * 0.95)))
    pts_shadow.append((330, 225))
    pts_main.append((330, 225))
    pygame.draw.polygon(screen, hill_main, pts_shadow)
    pygame.draw.polygon(screen, hill_light, pts_main)
    # A promising forest path leading to the top of the hill
    road_col = (145, 155, 170) if is_winter else (175, 150, 118)
    pygame.draw.lines(screen, road_col, False, [(185, 224), (155, 188), (125, 170), (95, 162)], 3)
    pygame.draw.lines(screen, road_col, False, [(185, 224), (155, 188)], 5)
    # Dense coniferous forest on a hillside (16 spruce trees; strictly no snow outside of winter!)
    dark_forest = tuple(max(0, c - 12) for c in forest_color)
    far_trees = [
        (18, 195, 0.36), (38, 182, 0.35), (58, 168, 0.34), (82, 155, 0.33),
        (108, 152, 0.33), (132, 156, 0.35), (158, 165, 0.36), (182, 176, 0.38),
        (206, 188, 0.40), (232, 200, 0.42), (30, 206, 0.40), (75, 188, 0.38),
        (115, 185, 0.37), (168, 196, 0.41), (200, 208, 0.43), (255, 210, 0.44)
    ]
    for idx, (tx, ty, sc) in enumerate(far_trees):
        t_col = dark_forest if idx % 2 == 0 else forest_color
        draw_layered_tree(screen, tx, ty, sc, t_col, bool(is_winter))
    # Mushrooms in the clearings along the path (in spring, summer, and autumn)
    if not is_winter:
        for mx, my, kind, active in mushrooms:
            if not active:
                continue
            pygame.draw.rect(screen, (235, 225, 205), (mx, my - 2, 2, 3))
            cap_col = (235, 155, 45) if kind == "chanterelle" else (140, 82, 42)
            pygame.draw.ellipse(screen, cap_col, (mx - 2, my - 4, 6, 3))
def draw_autumn_leaves(screen, fallen_leaves, leaf_piles, is_rainning):
    if is_rainning:
        for px, py in [(140, 248), (225, 310), (340, 345), (480, 330), (540, 390)]:
            pygame.draw.ellipse(screen, (85, 135, 185), (px - 8, py - 2, 16, 5))
    for lx, ly, lcol in fallen_leaves:
        pygame.draw.circle(screen, lcol, (lx, ly), 2)
    for px, py in leaf_piles:
        pygame.draw.ellipse(screen, (195, 95, 35), (px - 9, py - 6, 18, 9))
        pygame.draw.ellipse(screen, (235, 155, 45), (px - 7, py - 7, 14, 6))
def draw_boat(screen, x, y, state, tick, is_winter=False):
    bx, by = int(x), int(y)
    if state == "stored":
        # An upside-down boat on wooden supports by the house (242, 240)
        pygame.draw.line(screen, (95, 60, 35), (bx - 8, by + 2), (bx - 8, by + 6), 2)
        pygame.draw.line(screen, (95, 60, 35), (bx + 8, by + 2), (bx + 8, by + 6), 2)
        pygame.draw.polygon(screen, (115, 70, 38), [(bx - 13, by + 3), (bx + 13, by + 3), (bx + 9, by - 2), (bx - 9, by - 2)])
        if is_winter:
            pygame.draw.ellipse(screen, (238, 244, 250), (bx - 11, by - 4, 22, 5))
    elif state == "carried":
        # A boat being carried by two people over their heads/shoulders
        bob = abs(math.sin(tick * 0.2)) * 2
        cy = int(by - 14 - bob)
        pygame.draw.polygon(screen, (125, 78, 42), [(bx - 14, cy), (bx + 14, cy), (bx + 10, cy + 5), (bx - 10, cy + 5)])
    elif state == "water":
        # A boat is moving across the lake with 2 rowers inside!
        row_swing = math.sin(tick * 0.09) * 5
        pygame.draw.ellipse(screen, (150, 210, 245), (bx - 18, by + 2, 36, 6), 1)
        pygame.draw.polygon(screen, (125, 78, 42), [(bx - 15, by), (bx + 15, by), (bx + 11, by + 5), (bx - 11, by + 5)])
        pygame.draw.rect(screen, (65, 125, 195), (bx - 6, by - 6, 6, 6))
        pygame.draw.circle(screen, (240, 200, 170), (bx - 3, by - 9), 3)
        pygame.draw.rect(screen, (155, 85, 175), (bx + 2, by - 6, 6, 6))
        pygame.draw.circle(screen, (240, 200, 170), (bx + 5, by - 9), 3)
        pygame.draw.line(screen, (165, 115, 65), (bx - 3, by - 2), (int(bx - 9 + row_swing), by + 6), 1)
def draw_campfire(screen, x, y, tick, is_night=True, is_winter=False):
    # 1. A circle of stones and some logs are always there in the clearing.
    for dx, dy in [(-8, 2), (-4, 5), (4, 5), (8, 2), (0, -2)]:
        pygame.draw.circle(screen, (95, 100, 108), (x + dx, y + dy), 2)
    pygame.draw.line(screen, (95, 55, 30), (x - 6, y + 3), (x + 6, y - 1), 2)
    pygame.draw.line(screen, (80, 45, 25), (x + 6, y + 3), (x - 6, y - 1), 2)
    if is_winter:
        # In winter, a light layer of snow lies on top of the logs.
        pygame.draw.ellipse(screen, (235, 242, 248), (x - 7, y - 2, 14, 5))
    elif is_night:
        # At night (in spring, summer, and autumn), a bright flame burns!
        flicker = int(math.sin(tick * 0.35) * 2)
        pygame.draw.polygon(screen, (235, 95, 30), [(x - 5, y + 1), (x, y - 10 - flicker), (x + 5, y + 1)])
        pygame.draw.polygon(screen, (255, 210, 65), [(x - 3, y + 1), (x, y - 6 + flicker), (x + 3, y + 1)])
    else:
        # During the day in the warm seasons, you can see gray ash and a faint flame or glowing embers.
        pygame.draw.circle(screen, (70, 70, 75), (x, y + 1), 3)
def draw_autumn_fog(screen, time_of_day, tick):
    if 4.5 <= time_of_day <= 9.5:
        fog_surf = pygame.Surface((260, 70), pygame.SRCALPHA)
        shift = int(math.sin(tick * 0.015) * 12)
        pygame.draw.ellipse(fog_surf, (235, 240, 248, 75), (15 + shift, 15, 220, 32))
        pygame.draw.ellipse(fog_surf, (235, 240, 248, 55), (35 - shift, 28, 180, 26))
        screen.blit(fog_surf, (248, 232))
def draw_leafy_tree(screen, x, y, scale, season, kind="oak"):
    ix, iy = int(x), int(y)
    s = scale
    pygame.draw.ellipse(screen, (0, 0, 0, 35) if False else (45, 75, 40) if season == "autumn" else (195, 205, 218), 
                                                        (ix - int(14 * s), iy - int(3 * s), int(28 * s), int(7 * s)))
    trunk_w = max(2, int(4 * s))
    trunk_h = int(18 * s)
    if kind == "birch":
        pygame.draw.rect(screen, (238, 238, 240), (ix - trunk_w // 2, iy - trunk_h, trunk_w, trunk_h))
        pygame.draw.line(screen, (45, 45, 50), (ix - trunk_w // 2, iy - int(6 * s)), (ix + trunk_w // 2, iy - int(6 * s)), 1)
        pygame.draw.line(screen, (45, 45, 50), (ix - trunk_w // 2, iy - int(12 * s)), (ix + trunk_w // 2, iy - int(12 * s)), 1)
    else:
        pygame.draw.rect(screen, (95, 62, 38), (ix - trunk_w // 2, iy - trunk_h, trunk_w, trunk_h))
    if season == "winter":
        pygame.draw.line(screen, (85, 58, 38), (ix, iy - int(14 * s)), (ix - int(8 * s), iy - int(22 * s)), 2)
        pygame.draw.line(screen, (85, 58, 38), (ix, iy - int(14 * s)), (ix + int(8 * s), iy - int(22 * s)), 2)
        pygame.draw.ellipse(screen, (235, 242, 250), (ix - int(12 * s), iy - int(26 * s), int(24 * s), int(8 * s)))
        return
    if season == "autumn":
        if kind == "maple":
            c_dark, c_light = (185, 55, 35), (230, 95, 45)
        elif kind == "birch":
            c_dark, c_light = (210, 155, 35), (254, 200, 55)
        else:
            c_dark, c_light = (195, 115, 35), (235, 155, 50)
    elif season == "spring":
        if kind == "blossom":
            c_dark, c_light = (225, 155, 180), (252, 205, 220)
        else:
            c_dark, c_light = (75, 155, 60), (115, 195, 80)
    else:
        c_dark, c_light = (42, 115, 48), (68, 150, 62)
    cy = iy - int(23 * s)
    r_main = max(5, int(13 * s))
    r_side = max(4, int(10 * s))
    pygame.draw.circle(screen, c_dark, (ix - int(7 * s), cy + int(2 * s)), r_side)
    pygame.draw.circle(screen, c_dark, (ix + int(7 * s), cy + int(2 * s)), r_side)
    pygame.draw.circle(screen, c_dark, (ix, cy - int(2 * s)), r_main)
    pygame.draw.circle(screen, c_light, (ix - int(2 * s), cy - int(4 * s)), int(r_main * 0.78))

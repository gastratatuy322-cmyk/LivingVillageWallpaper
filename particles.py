import pygame
import random
import math
class WeatherSystem:
    # Manages clouds, precipitation, fireworks, birds, butterflies, leaves, and fireflies.
    def __init__(self, width, height):
        self.width = width
        self.height = height
        # Drifting sky clouds
        self.clouds = [
            {"x": random.randint(0, width), "y": random.randint(25, 85),
             "speed": random.uniform(0.15, 0.35), "scale": random.uniform(0.8, 1.3)}
            for _ in range(5)
        ]
        # Winter snow particles and fireworks
        self.snow = [
            [random.uniform(0, width), random.uniform(0, height), random.uniform(0.6, 1.8), random.uniform(1, 3)]
            for _ in range(200)
        ]
        self.fireworks = []
        # Spring rain drops, butterflies, and migrating bird flock
        self.rain = [
            [random.randint(0, width + 60), random.randint(0, height), random.uniform(6.5, 9.5), random.randint(7, 12)]
            for _ in range(130)
        ]
        self.butterflies = [
            [random.randint(180, 650), random.randint(240, 410),
             random.choice([(245, 210, 65), (235, 130, 195), (115, 205, 245)]), random.uniform(0, 6.28)]
            for _ in range(6)
        ]
        self.bird_flock_x = -80.0
        # Autumn falling leaves
        self.autumn_leaves = [
            [random.randint(0, width), random.randint(0, height), random.uniform(0.5, 1.1),
             random.choice([(225, 125, 35), (205, 65, 45), (240, 175, 45)]), random.uniform(0, 6.28)]
            for _ in range(55)
        ]
        # Summer night fireflies
        self.fireflies = [
            [random.randint(150, 720), random.randint(235, 420), random.uniform(0, 6.28)]
            for _ in range(28)
        ]
    def update_and_draw_clouds(self, screen, is_night, is_winter=False, weather_mode="snow"):
        # Updates cloud movement and renders clouds tinted by time of day and weather.
        if is_night:
            col = (45, 55, 85)
        elif is_winter and weather_mode == "blizzard":
            col = (135, 145, 160)
        elif is_winter and weather_mode == "snow":
            col = (195, 205, 218)
        else:
            col = (245, 248, 255)
        for c in self.clouds:
            speed_mult = 2.4 if (is_winter and weather_mode == "blizzard") else 1.0
            c["x"] += c["speed"] * speed_mult
            if c["x"] > self.width + 60:
                c["x"] = -80
            cx, cy, s = int(c["x"]), int(c["y"]), c["scale"]
            pygame.draw.circle(screen, col, (cx, cy), int(14 * s))
            pygame.draw.circle(screen, col, (cx + int(12 * s), cy - int(4 * s)), int(16 * s))
            pygame.draw.circle(screen, col, (cx + int(26 * s), cy), int(13 * s))
    def update_and_draw_snow(self, screen, tick, weather_mode="snow"):
        # Updates and draws winter snowflakes and festive fireworks.
        if weather_mode != "clear":
            active_flakes = self.snow if weather_mode == "blizzard" else self.snow[:65]
            wind_x = -2.2 if weather_mode == "blizzard" else 0.0
            speed_mult = 1.9 if weather_mode == "blizzard" else 1.0
            for f in active_flakes:
                fx, fy, fspeed, fsize = f
                fy += fspeed * speed_mult
                fx += wind_x + math.sin(tick * 0.03 + fy * 0.05) * (0.8 if weather_mode == "blizzard" else 0.3)
                if fy > self.height:
                    fy = -5
                    fx = random.randint(0, self.width)
                if fx < 0:
                    fx += self.width
                f, f = fx, fy
                pygame.draw.circle(screen, (245, 250, 255), (int(fx), int(fy)), fsize)
        self.update_and_draw_fireworks(screen)
    def spawn_firework(self):
        # Spawns a radial burst of colorful firework sparks in the night sky.
        cx = random.randint(180, 650)
        cy = random.randint(35, 115)
        color = random.choice([(225, 80, 80), (255, 220, 70), (80, 210, 255), (190, 110, 255), (90, 255, 140)])
        for i in range(24):
            angle = (2 * math.pi / 24) * i
            speed = random.uniform(1.2, 2.8)
            self.fireworks.append([cx, cy, math.cos(angle) * speed, math.sin(angle) * speed, 45, color])
    def update_and_draw_fireworks(self, screen):
        # Updates firework spark trajectories and fades them out.
         for fw in self.fireworks[:]:
            fw[0] += fw[2]
            fw[1] += fw[3]
            fw[3] += 0.04
            fw[4] -= 1
            if fw[4] <= 0:
                self.fireworks.remove(fw)
            else:
                pygame.draw.circle(screen, fw[5], (int(fw[0]), int(fw[1])), 2)
    def update_and_draw_spring(self, screen, tick, is_raining):
        # Renders spring rain streaks with ground splashes, butterflies, and migrating birds.
        # 1. Slanted rain streaks and ground splash rings
        if is_raining:
            for i in range(len(self.rain)):
                rx, ry, rspeed, rlen = self.rain[i]
                ry += rspeed
                rx -= 1.8
                if ry > self.height - 15:
                    pygame.draw.ellipse(screen, (175, 215, 250), (int(rx) - 3, int(ry) - 1, 6, 2), 1)
                    ry = random.randint(-30, -5)
                    rx = random.randint(0, self.width + 80)
                if rx < -20:
                    rx += self.width + 80
                self.rain[i] = [rx, ry, rspeed, rlen]
                pygame.draw.line(screen, (145, 195, 245), (int(rx), int(ry)), (int(rx - 2), int(ry + rlen)), 1)
        # 2. Butterflies fluttering over the meadow when dry
        if not is_raining:
            for i in range(len(self.butterflies)):
                bx, by, bcol, phase = self.butterflies[i]
                bx += math.cos(tick * 0.02 + phase) * 0.7
                by += math.sin(tick * 0.04 + phase) * 0.5
                self.butterflies[i] = [bx, by, bcol, phase]
                wing = 2 if (tick + int(phase * 10)) % 8 < 4 else 1
                pygame.draw.circle(screen, bcol, (int(bx - wing), int(by)), 2)
                pygame.draw.circle(screen, bcol, (int(bx + wing), int(by)), 2)
        # 3. V-formation bird flock flying across the sky
        self.bird_flock_x += 0.65
        if self.bird_flock_x > self.width + 120:
            self.bird_flock_x = -120.0
        bx, by = int(self.bird_flock_x), 68
        for i in range(5):
            ox = -i * 10
            oy = abs(i - 2) * 6 - 12
            flap = int(math.sin(tick * 0.25 + i) * 2)
            pygame.draw.line(screen, (55, 60, 75), (bx + ox - 3, by + oy + flap), (bx + ox, by + oy), 1)
            pygame.draw.line(screen, (55, 60, 75), (bx + ox, by + oy), (bx + ox + 3, by + oy + flap), 1)
    def update_and_draw_autumn(self, screen, tick, autumn_weather):
        # Renders drifting golden/crimson autumn leaves and southbound migrating birds.
        leaf_limit = len(self.autumn_leaves) if autumn_weather == "windy" else 28
        wind_speed = 1.6 if autumn_weather == "windy" else 0.4
        for i in range(leaf_limit):
            lx, ly, lspeed, lcol, phase = self.autumn_leaves[i]
            ly += lspeed * (1.4 if autumn_weather == "windy" else 1.0)
            lx += wind_speed + math.sin(tick * 0.025 + phase) * 0.6
            if ly > self.height - 15:
                ly = random.randint(-20, 180)
                lx = random.randint(-40, self.width)
            if lx > self.width + 20:
                lx = -20
            self.autumn_leaves[i] = [lx, ly, lspeed, lcol, phase]
            pygame.draw.ellipse(screen, lcol, (int(lx), int(ly), 4, 2))
        self.bird_flock_x += 0.75
        if self.bird_flock_x > self.width + 140:
            self.bird_flock_x = -140.0
        bx, by = int(self.bird_flock_x), 62
        for i in range(6):
            ox = -i * 9
            oy = abs(i - 2.5) * 6 - 12
            flap = int(math.sin(tick * 0.25 + i) * 2)
            pygame.draw.line(screen, (55, 60, 75), (bx + ox - 3, by + oy + flap), (bx + ox, by + oy), 1)
            pygame.draw.line(screen, (55, 60, 75), (bx + ox, by + oy), (bx + ox + 3, by + oy + flap), 1)
    def update_and_draw_summer_night(self, screen, tick, fire_x, fire_y):
        # Renders rising campfire sparks and glowing fireflies over the summer grass.
        for i in range(6):
            sy = fire_y - ((tick * 0.6 + i * 9) % 34)
            sx = fire_x + math.sin(tick * 0.08 + i * 2) * 5
            pygame.draw.circle(screen, (255, 195, 70), (int(sx), int(sy)), 1)
        for i, (fx, fy, phase) in enumerate(self.fireflies):
            fx += math.cos(tick * 0.015 + phase) * 0.35
            fy += math.sin(tick * 0.02 + phase) * 0.25
            self.fireflies[i] = [fx, fy, phase]
            glow = math.sin(tick * 0.07 + phase)
            if glow > 0.1:
                pygame.draw.circle(screen, (195, 255, 95), (int(fx), int(fy)), 2 if glow > 0.6 else 1)
                
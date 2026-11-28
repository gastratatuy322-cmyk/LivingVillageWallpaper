import pygame
import math
class Villager:
    def __init__(self, x, y, coat_color, waypoints, is_lumberjack=False):
        self.x = float(x)
        self.y = float(y)
        self.coat_color = coat_color
        self.waypoints = waypoints
        self.target_idx = 0
        self.speed = 0.7
        self.walk_phase = 0.0
        self.carrying_tree = False
        self.is_lumberjack = is_lumberjack
        self.hidden = False
        self.has_shovel = False
        self.tool = None
    def update(self):
        if self.hidden or not self.waypoints:
            return
        self.target_idx %= len(self.waypoints)
        tx, ty = self.waypoints[self.target_idx]
        dx, dy = tx - self.x, ty - self.y
        dist = math.hypot(dx, dy)
        if dist < 3.0:
            self.target_idx = (self.target_idx + 1) % len(self.waypoints)
        else:
            self.x += (dx / dist) * self.speed
            self.y += (dy / dist) * self.speed
            self.walk_phase += 0.25
    def draw(self, screen, is_winter):
        if self.hidden:
            return
        s = getattr(self, "scale", 1.0)
        ix, iy = int(self.x), int(self.y)
        bob = abs(math.sin(self.walk_phase)) * 2 * s
        pygame.draw.line(screen, (40, 40, 50), (ix - int(2 * s), iy - int(5 * s)), (ix - int(2 * s), iy), max(1, int(2 * s)))
        pygame.draw.line(screen, (40, 40, 50), (ix + int(2 * s), iy - int(5 * s)), (ix + int(2 * s), iy), max(1, int(2 * s)))
        pygame.draw.rect(screen, self.coat_color, (ix - int(4 * s), int(iy - 13 * s - bob), max(3, int(8 * s)), max(4, int(9 * s))))
        pygame.draw.circle(screen, (240, 200, 170), (ix, int(iy - 16 * s - bob)), max(2, int(3.5 * s)))
        # Tools (drawn only at normal scale in the foreground)
        if s > 0.8:
            if self.has_shovel and is_winter:
                swing = math.sin(self.walk_phase) * 4
                pygame.draw.line(screen, (130, 80, 45), (ix + 2, iy - 10), (ix + 8, int(iy - 2 + swing)), 2)
                pygame.draw.rect(screen, (170, 180, 190), (ix + 6, int(iy - 3 + swing), 5, 4))
            elif self.tool == "hoe":
                swing = math.sin(self.walk_phase) * 5
                hx, hy = int(ix + 7), int(iy - 2 + swing)
                pygame.draw.line(screen, (130, 80, 45), (ix + 2, iy - 10), (hx, hy), 2)
                pygame.draw.line(screen, (165, 175, 185), (hx - 3, hy), (hx + 3, hy), 2)
            elif self.tool == "can":
                cx, cy = int(ix + 7), int(iy - 5)
                pygame.draw.rect(screen, (95, 145, 195), (cx - 3, cy - 3, 6, 6))
                pygame.draw.line(screen, (95, 145, 195), (cx + 3, cy), (cx + 7, cy - 3), 2)
                if int(self.walk_phase * 3) % 2 == 0:
                    pygame.draw.circle(screen, (120, 200, 255), (cx + 9, cy + 1), 1)
                    pygame.draw.circle(screen, (120, 200, 255), (cx + 11, cy + 4), 1)
            elif self.tool == "basket":
                bx, by = int(ix + 7), int(iy - 5)
                pygame.draw.polygon(screen, (175, 120, 65), [(bx - 4, by), (bx + 4, by), (bx + 3, by + 5), (bx - 3, by + 5)])
                pygame.draw.arc(screen, (135, 85, 45), (bx - 4, by - 4, 8, 6), 0, math.pi, 1)
            elif self.tool == "scythe":
                swing = math.sin(self.walk_phase) * 6
                sx, sy = int(ix + 7), int(iy - 3 + swing)
                pygame.draw.line(screen, (130, 80, 45), (ix + 2, iy - 12), (sx, sy), 2)
                pygame.draw.arc(screen, (195, 205, 215), (sx - 2, sy - 4, 12, 8), 0.2, 2.8, 2)
            elif self.tool == "rake":
                swing = math.sin(self.walk_phase) * 4
                rx, ry = int(ix + 7), int(iy - 2 + swing)
                pygame.draw.line(screen, (130, 80, 45), (ix + 2, iy - 11), (rx, ry), 2)
                pygame.draw.line(screen, (150, 100, 55), (rx - 4, ry), (rx + 4, ry), 2)
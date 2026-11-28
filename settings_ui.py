import pygame
from datetime import datetime
# Interactive overlay settings panel for season, time, FPS, and desktop icons.
class SettingsMenu:
    def __init__(self):
        self.visible = False
        self.auto_season = True
        self.auto_time = True
        self.target_fps = 30

        self.font_title = pygame.font.SysFont("arial", 16, bold=True)
        self.font_btn = pygame.font.SysFont("arial", 13)
        self.buttons = []

        self.gear_surf = pygame.Surface((26, 22), pygame.SRCALPHA)
        self.panel = pygame.Surface((340, 285), pygame.SRCALPHA)
    # Determines the current meteorological season from the system clock.
    def get_real_season(self):
        month = datetime.now().month
        if month in (12, 1, 2):
            return "winter"
        elif month in (3, 4, 5):
            return "spring"
        elif month in (6, 7, 8):
            return "summer"
        return "autumn"
    # Returns the current system time as a floating-point hour (0.0 - 24.0).
    def get_real_time(self):
        now = datetime.now()
        return now.hour + now.minute / 60.0
    # Maps physical screen click coordinates to the virtual canvas and returns button action.
    def handle_click(self, mouse_pos, window_size, base_size=(800, 450)):
        wx, wy = window_size
        mx, my = mouse_pos
        bw, bh = base_size
        bx = int(mx * bw / max(1, wx))
        by = int(my * bh / max(1, wy))
        # Top-right corner menu toggle button
        if 768 <= bx <= 794 and 6 <= by <= 30:
            self.visible = not self.visible
            return None
        if not self.visible:
            return None
        for rect, action in self.buttons:
            if rect.collidepoint(bx, by):
                return action
        return None
    # Renders the corner menu icon and the modal settings panel when visible.
    def draw(self, screen, current_season, time_of_day):
        self.gear_surf = pygame.Surface((26, 22), pygame.SRCALPHA)
        pygame.draw.rect(self.gear_surf, (20, 25, 35, 130), (0, 0, 26, 22), border_radius=5)
        for dy in (6, 11, 16):
            pygame.draw.line(self.gear_surf, (235, 240, 245, 210), (6, dy), (20, dy), 2)
        screen.blit(self.gear_surf, (768, 6))
        if not self.visible:
            return
        # Semi-transparent modal background
        self.panel = pygame.Surface((340, 285), pygame.SRCALPHA)
        pygame.draw.rect(self.panel, (18, 22, 32, 225), (0, 0, 340, 285), border_radius=10)
        pygame.draw.rect(self.panel, (95, 120, 155, 200), (0, 0, 340, 285), 2, border_radius=10)
        screen.blit(self.panel, (230, 82))
        title = self.font_title.render("LIVE WALLPAPER SETTINGS", True, (240, 245, 255))
        screen.blit(title, (295, 92))
        self.buttons.clear()
        def add_btn(x, y, w, h, text, action, active=False):
            rect = pygame.Rect(x, y, w, h)
            bg = (65, 130, 195) if active else (42, 50, 68)
            pygame.draw.rect(screen, bg, rect, border_radius=5)
            pygame.draw.rect(screen, (110, 135, 170), rect, 1, border_radius=5)
            lbl = self.font_btn.render(text, True, (245, 248, 255))
            screen.blit(lbl, (x + (w - lbl.get_width()) // 2, y + (h - lbl.get_height()) // 2))
            self.buttons.append((rect, action))
        # Season selection controls
        screen.blit(self.font_btn.render("Season of the year:", True, (180, 195, 215)), (246, 122))
        add_btn(246, 140, 62, 24, "Auto", "season_auto", self.auto_season)
        add_btn(312, 140, 58, 24, "Autumn", "season_autumn", not self.auto_season and current_season == "autumn")
        add_btn(374, 140, 56, 24, "Winter", "season_winter", not self.auto_season and current_season == "winter")
        add_btn(434, 140, 58, 24, "Spring", "season_spring", not self.auto_season and current_season == "spring")
        add_btn(496, 140, 56, 24, "Summer", "season_summer", not self.auto_season and current_season == "summer")
        # Time of day controls
        screen.blit(self.font_btn.render(f"Times of Day ({int(time_of_day):02d}:00):", True, (180, 195, 215)), (246, 174))
        add_btn(246, 192, 85, 24, "PC Clock", "time_auto", self.auto_time)
        add_btn(336, 192, 68, 24, "Cycle", "time_cycle", not self.auto_time)
        add_btn(409, 192, 44, 24, "Morning", "time_morning", False)
        add_btn(457, 192, 44, 24, "Day", "time_day", False)
        add_btn(505, 192, 47, 24, "Night", "time_night", False)
        # Frame rate / CPU load controls
        screen.blit(self.font_btn.render("Optimization (CPU load):", True, (180, 195, 215)), (246, 226))
        add_btn(246, 244, 150, 24, "30 FPS (Economy CPU)", "fps_30", self.target_fps == 30)
        add_btn(402, 244, 150, 24, "60 FPS (Smoothly)", "fps_60", self.target_fps == 60)
        # Desktop icon visibility and menu close buttons
        add_btn(246, 282, 306, 26, "Hide / Show labels (F10)", "toggle_icons", False)
        add_btn(246, 316, 306, 26, "Close the settings menu (F9)", "close_menu", False)

import math
import random
from config import JANITOR_ROUTE, CART_DELIVERY_PATH, DROP_STOPS, BED_PASSES, VILLAGER_SPECS
# Assigns a new waypoint path to a villager if it differs from the current one.
def set_route(unit, path):
    if unit.waypoints != path:
        unit.waypoints = path
        unit.target_idx = 0
# Manages seasonal state machines, villager tasks, crops, and weather timers
class SeasonManager:
    def __init__(self):
        self.reset_all({})
# Resets all seasonal timers, counters, props, and villager default routes
    def reset_all(self, villagers):
        # Winter state
        self.winter_progress = 0.0
        self.cleared_spots = set()
        self.janitor_cleaning = True
        self.last_snowfall_tick = 0
        self.winter_weather = "snow"
        self.weather_timer = 900
        #  Wood cart & woodshed state
        self.cart_x, self.cart_y = 742.0, 302.0
        self.cart_state = "idle"
        self.logs_in_cart = 0
        self.cart_timer = 0
        self.cart_step = 0
        self.house_wood = [4, 4, 4, 4, 4, 4]
        # Holiday tree, snowman & sledding state
        self.ornaments_placed = 0
        self.snowman_stage = 0
        self.tree_cooldown = 0
        self.snow_cooldown = 0
        self.sled_state = "walking_up"
        # Spring garden & fishing state
        self.plowed_beds = 0
        self.planted_beds = 0
        self.watered_beds = 0
        self.garden_step = 0

        self.crops = [[0 for _ in range(9)] for _ in range(4)]
        for name, v in villagers.items():
            v.hidden = False
            v.has_shovel = False
            v.tool = None
            v.speed = 0.7
            set_route(v, list(VILLAGER_SPECS[name]["route"]))

        self.spring_weather = "clear"
        self.spring_weather_timer = 900
        self.spring_rain_timer = 1100
        self.harvested_crates = 0
        self.harvester_state = "idle"
        self.target_bed = 0

        self.is_fishing = False
        self.fish_timer = 0
        self.caught_fish_timer = 0
        # Summer meadow & boat state
        self.grass_spots = [[x, y, True] for x in range(645, 786, 16) for y in range(368, 433, 14)]
        self.haystacks = []
        self.mowed_counter = 0
        self.cart_cargo = "wood"
        self.cart_scale = 1.0

        self.cart_hidden = False
        self.forest_timer = 0
        # Forest hill mushrooms state
        self.hill_mushrooms = [
            [145, 182, "boletus", True],
            [118, 168, "chanterelle", True],
            [92, 162, "boletus", True],
            [65, 168, "chanterelle", True]
        ]
        self.mushroom_state = "idle"
        self.mushrooms_timer = 0
        self.mush_target_idx = 0


        self.autumn_weather = "clear"
        self.autumn_weather_timer = 900
        self.fallen_leaves = [
            (random.randint(40, 720), random.randint(245, 405), random.choice([(225, 125, 35), (205, 65, 45), 
            (240, 175, 45)]))
            for _ in range(45)
        ]
        self.leaf_piles = []
        self.raking_active = True

        self.boat_state = "stored"
        self.boat_x, self.boat_y = 242.0, 240.0
    def update(self, season, villagers, tick, is_night, weather):
        if season == "winter":
            self._update_winter(villagers, tick, is_night, weather)
        elif season == "spring":
            self._update_spring(villagers)
        elif season == "summer":
            self._update_summer(villagers, is_night, tick)
            self._update_mushroom_forager(villagers)
        elif season == "autumn": 
            self._update_mushroom_forager(villagers) 
        elif season == "autumn":
            for name, v in villagers.items():
                if name not in ("extra_5", "janitor"):
                    base_route = list(VILLAGER_SPECS[name]["route"])
                    v.hidden = (base_route == [(0, 0)])
                    v.has_shovel = False
                    v.tool = None
                    v.speed = 0.7
                    v.scale = 1.0
                    set_route(v, base_route)
            self._update_autumn(villagers, tick)
            self._update_mushroom_forager(villagers)
    def _update_winter(self, villagers, tick, is_night, weather):
        janitor = villagers["janitor"]
        # Weather randomizer and snowstorm
        self.weather_timer -= 1
        if self.weather_timer <= 0:
            self.winter_weather = random.choices(["clear", "snow", "blizzard"], weights=[35, 45, 20])[0]
            self.weather_timer = random.randint(900, 1800)
            if self.winter_weather == "blizzard":
                self.cleared_spots.clear()
                self.janitor_cleaning = True
                janitor.target_idx = 0
        if tick - self.last_snowfall_tick > 4800 and is_night and not self.janitor_cleaning:
            self.cleared_spots.clear()
            self.janitor_cleaning = True
            janitor.target_idx = 0
            self.last_snowfall_tick = tick
        # Street cleaner
        if self.janitor_cleaning:
            janitor.has_shovel = True
            set_route(janitor, JANITOR_ROUTE)
            if tick % 2 == 0:
                self.cleared_spots.add((int(janitor.x), int(janitor.y)))
            end_x, end_y = JANITOR_ROUTE[-1]
            if janitor.target_idx == len(JANITOR_ROUTE) - 1 and math.hypot(janitor.x - end_x, janitor.y - end_y) < 6:
                self.janitor_cleaning = False
                janitor.has_shovel = False
        else:
            janitor.has_shovel = False
            set_route(janitor, list(VILLAGER_SPECS["janitor"]["route"]))
        # Ice Rink and Sleds
        set_route(villagers["skater_1"], [(310, 265), (435, 265), (375, 285)])
        set_route(villagers["skater_2"], [(440, 255), (315, 275), (375, 250)])
        sledder = villagers["sledder"]
        if self.sled_state == "walking_up":
            sledder.speed = 0.7
            set_route(sledder, [(615, 395), (685, 382), (748, 366)])
            if math.hypot(sledder.x - 748, sledder.y - 366) < 6:
                self.sled_state = "sliding"
        else:
            sledder.speed = 3.2
            set_route(sledder, [(580, 418)])
            if math.hypot(sledder.x - 580, sledder.y - 418) < 6:
                self.sled_state = "walking_up"
        # Firewood consumption in homes
        if tick % 1500 == 0:
            for i in range(len(self.house_wood)):
                if self.house_wood[i] > 0:
                    self.house_wood[i] -= 1
        # Lumberjacks by Name
        self.winter_progress = min(1.0, self.winter_progress + 0.0005)
        lumber_names = ["lumber_1", "lumber_2", "lumber_3"]
        driver = villagers["lumber_3"]
        for idx, lname in enumerate(lumber_names):
            lj = villagers[lname]
            if self.winter_progress < 0.18:
                set_route(lj, [(675, 215)])
                if math.hypot(lj.x - 675, lj.y - 215) < 8:
                    lj.hidden = True
            elif self.winter_progress < 0.35:
                lj.hidden = False
                set_route(lj, [(555 + idx * 10, 340)])
            else:
                self._update_wood_cart(idx, lj, driver)
        # Decorator of the Christmas tree and sculptor of the snowman
        if self.winter_progress >= 0.35:
            tw = villagers["decorator"]
            if self.ornaments_placed < 9:
                if math.hypot(tw.x - 552, tw.y - 342) >= 8:
                    set_route(tw, [(390, 345), (515, 325), (552, 342)])
                else:
                    set_route(tw, [(552, 342)])
                    if self.tree_cooldown == 0:
                        self.ornaments_placed += 1
                        self.tree_cooldown = 45
                    else:
                        self.tree_cooldown -= 1
            else:
                set_route(tw, [(390, 345), (515, 325), (565, 340), (515, 325)])
            sw = villagers["sculptor"]
            if self.snowman_stage < 3:
                if math.hypot(sw.x - 505, sw.y - 358) >= 22:
                    set_route(sw, [(390, 345), (492, 358), (518, 358), (505, 348)])
                else:
                    set_route(sw, [(492, 358), (518, 358), (505, 348)])
                    if self.snow_cooldown == 0:
                        self.snowman_stage += 1
                        self.snow_cooldown = 80
                    else:
                        self.snow_cooldown -= 1
            else:
                set_route(sw, list(VILLAGER_SPECS["sculptor"]["route"]))
        if is_night and self.ornaments_placed >= 9 and tick % 55 == 0:
            weather.spawn_firework()
    def _update_wood_cart(self, idx, lj, driver):
        if self.cart_state == "idle":
            lj.hidden = False
            set_route(lj, [(700 + idx * 10, 298)])
            self.cart_x += (742.0 - self.cart_x) * 0.1
            self.cart_y += (302.0 - self.cart_y) * 0.1
            if 0 in self.house_wood:
                self.cart_state = "to_forest"
        elif self.cart_state == "to_forest":
            lj.hidden = False
            set_route(lj, [(675, 215)])
            self.cart_x += (driver.x + 14 - self.cart_x) * 0.25
            self.cart_y += (driver.y - self.cart_y) * 0.25
            if math.hypot(driver.x - 675, driver.y - 215) < 8:
                self.cart_state = "chopping"
                self.cart_timer = 0
        elif self.cart_state == "chopping":
            lj.hidden = True
            self.cart_timer += 1
            if self.cart_timer > 200:
                self.cart_state = "delivering"
                self.logs_in_cart = 6
                self.cart_step = 0
        elif self.cart_state == "delivering":
            lj.hidden = False
            if idx < 2:
                set_route(lj, [(700 + idx * 10, 298)])
            else:
                tx, ty = CART_DELIVERY_PATH[self.cart_step]
                set_route(lj, [(tx, ty)])
                self.cart_x += (lj.x + 14 - self.cart_x) * 0.25
                self.cart_y += (lj.y - self.cart_y) * 0.25
                if math.hypot(lj.x - tx, lj.y - ty) < 6:
                    if self.cart_step in DROP_STOPS and self.logs_in_cart > 0:
                        self.house_wood[DROP_STOPS[self.cart_step]] = 4
                        self.logs_in_cart -= 1
                    self.cart_step += 1
                    if self.cart_step >= len(CART_DELIVERY_PATH):
                        self.cart_step = 0
                        self.cart_state = "idle"
    def _update_spring(self, villagers):
        fisher = villagers["extra_2"]
        fisher.hidden = False
        spot_x, spot_y = 365, 306
        if math.hypot(fisher.x - spot_x, fisher.y - spot_y) >= 5:
            set_route(fisher, [(390, 345), (spot_x, spot_y)])
            self.is_fishing = False
        else:
            set_route(fisher, [(spot_x, spot_y)])
            self.is_fishing = True
            self.fish_timer = (self.fish_timer + 1) % 360
            if self.fish_timer == 310:
                self.caught_fish_timer = 45
            if self.caught_fish_timer > 0:
                self.caught_fish_timer -= 1
        self.spring_weather_timer -= 1
        if self.spring_weather_timer <= 0:
            self.spring_weather = random.choices(("clear", "rain"), weights=(65, 35)).pop()
            self.spring_weather_timer = random.randint(800, 1600)
        is_raining = (self.spring_weather == "rain")
        if is_raining and self.planted_beds > 0:
            self.watered_beds = 4
        farmer = villagers["farmer"]
        tx, ty = BED_PASSES[self.garden_step]
        if self.plowed_beds < 4:
            farmer.tool = "hoe"
            set_route(farmer, [(tx, ty)])
            if math.hypot(farmer.x - tx, farmer.y - ty) < 4:
                if self.garden_step % 2 == 1:
                    self.plowed_beds += 1
                self.garden_step = (self.garden_step + 1) % len(BED_PASSES)
        elif self.planted_beds < 4:
            farmer.tool = None
            set_route(farmer, [(tx, ty)])
            if math.hypot(farmer.x - tx, farmer.y - ty) < 4:
                if self.garden_step % 2 == 1:
                    self.planted_beds += 1
                self.crops[self.planted_beds - 1] = [1] * 9
                self.garden_step = (self.garden_step + 1) % len(BED_PASSES)
        elif self.watered_beds < 4:
            farmer.tool = "can"
            set_route(farmer, [(tx, ty)])
            if math.hypot(farmer.x - tx, farmer.y - ty) < 4:
                if self.garden_step % 2 == 1:
                    self.watered_beds += 1
                self.garden_step = (self.garden_step + 1) % len(BED_PASSES)
        else:
            farmer.tool = None
            set_route(farmer, list(VILLAGER_SPECS["farmer"]["route"]))
        if self.planted_beds > 0:
            r = random.randint(0, 3)
            c = random.randint(0, 8)
            growth_chance = 0.045 if self.watered_beds > r else 0.015
            if 1 <= self.crops[r][c] < 3 and random.random() < growth_chance:
                self.crops[r][c] += 1
        self.spring_rain_timer -= 1
        harvester = villagers["extra_1"]
        bed_ys = [374, 383, 392, 401]
        if self.harvester_state == "idle":
            ready_row = next((r for r in range(4) if all(s == 3 for s in self.crops[r])), -1)
            if ready_row != -1:
                harvester.hidden = False
                harvester.tool = "basket"
                self.target_bed = ready_row
                self.harvester_state = "to_bed"
            else:
                harvester.tool = None
                set_route(harvester, [(185, 345), (340, 345)])
        elif self.harvester_state == "to_bed":
            tx, ty = 62, bed_ys[self.target_bed]
            set_route(harvester, [(185, 345), (tx, ty)])
            if math.hypot(harvester.x - tx, harvester.y - ty) < 5:
                self.harvester_state = "collecting"
        elif self.harvester_state == "collecting":
            tx, ty = 162, bed_ys[self.target_bed]
            set_route(harvester, [(tx, ty)])
            if math.hypot(harvester.x - tx, harvester.y - ty) < 5:
                for col in range(9):
                    self.crops[self.target_bed][col] = 0
                self.harvester_state = "to_crates"
        elif self.harvester_state == "to_crates":
            set_route(harvester, [(180, 385)])
            if math.hypot(harvester.x - 180, harvester.y - 385) < 6:
                self.harvested_crates = min(4, self.harvested_crates + 1)
                if all(all(s == 0 for s in row) for row in self.crops):
                    self.plowed_beds = 0
                    self.planted_beds = 0
                    self.watered_beds = 0
                    self.garden_step = 0
                self.harvester_state = "idle"
    def _update_summer(self, villagers, tick, is_night):
        # 1. Evening campfire gathering for eastern villagers
        right_guests = [
            ("walker_3", (510, 266)),
            ("skater_2", (540, 266)),
            ("extra_4",  (525, 280))
        ]
        for name, (gx, gy) in right_guests:
            guest = villagers[name]
            guest.hidden = False
            if is_night:
                if math.hypot(guest.x - gx, guest.y - gy) < 6:
                    set_route(guest, [(gx, gy)])
                else:
                    set_route(guest, [(515, 325), (gx, gy)])
            else:
                set_route(guest, [(515, 325), (565, 340), (615, 360)])
        # 2. Meadow mowing and random grass regrowth ticks
        mower = villagers["extra_3"]
        mower.hidden = False
        mow_passes = [
            (645, 368), (785, 368),
            (785, 382), (645, 382),
            (645, 396), (785, 396),
            (785, 410), (645, 410),
            (645, 424), (785, 424)
        ]
        idx = random.randrange(len(self.grass_spots))
        gx, gy, grown = self.grass_spots[idx]
        if not grown and random.random() < 0.015:
            self.grass_spots[idx] = (gx, gy, True)
        if any(g for _, _, g in self.grass_spots):
            mower.tool = "scythe"
            set_route(mower, mow_passes)
            before = sum(1 for _, _, g in self.grass_spots if g)
            self.grass_spots = [
                (x, y, False if math.hypot(x - mower.x, y - mower.y) < 16 else g)
                for x, y, g in self.grass_spots
            ]
            after = sum(1 for _, _, g in self.grass_spots if g)
            if before > after:
                self.mowed_counter += (before - after)
                if self.mowed_counter >= 10 and len(self.haystacks) < 4:
                    self.mowed_counter = 0
                    self.haystacks.append((int(mower.x), int(mower.y)))
        else:
            mower.tool = None
            set_route(mower, [(565, 340), (615, 360)])
        # 3. Hay cart transport through the forest up to the distant mountain barn
        driver = villagers["lumber_1"]
        driver.has_shovel = False
        driver.tool = None
        if self.cart_state == "idle":
            driver.scale = 1.0
            self.cart_scale = 1.0
            set_route(driver, [(700, 298)])
            self.cart_x += (742.0 - self.cart_x) * 0.1
            self.cart_y += (302.0 - self.cart_y) * 0.1
            if len(self.haystacks) >= 3:
                self.cart_state = "loading_hay"
        elif self.cart_state == "loading_hay":
            hx, hy = self.haystacks[0]
            set_route(driver, [(615, 360), (hx, hy)])
            self.cart_x += (driver.x + 14 - self.cart_x) * 0.25
            self.cart_y += (driver.y - self.cart_y) * 0.25
            if math.hypot(driver.x - hx, driver.y - hy) < 12:
                self.haystacks.clear()
                self.cart_cargo = "hay"
                self.logs_in_cart = 6
                self.cart_state = "to_barn"
        elif self.cart_state == "to_barn":
            set_route(driver, [(615, 360), (565, 340), (695, 298), (695, 222)])
            self.cart_x += (driver.x + 14 - self.cart_x) * 0.25
            self.cart_y += (driver.y - self.cart_y) * 0.25
            if math.hypot(driver.x - 695, driver.y - 222) < 6:
                driver.hidden = True
                self.cart_hidden = True
                self.forest_timer = 90
                self.cart_state = "in_forest_up"
        elif self.cart_state == "in_forest_up":
            self.forest_timer -= 1
            if self.forest_timer <= 0:
                driver.x, driver.y = 665.0, 188.0
                driver.scale = 0.52
                self.cart_scale = 0.52
                self.cart_x, self.cart_y = 673.0, 188.0
                driver.hidden = False
                self.cart_hidden = False
                self.cart_state = "climbing_hill"
        elif self.cart_state == "climbing_hill":
            set_route(driver, [(625, 162), (592, 140)])
            t = max(0.0, min(1.0, (188 - driver.y) / 48.0))
            driver.scale = 0.52 - t * 0.14
            self.cart_scale = driver.scale
            self.cart_x += (driver.x + 14 * self.cart_scale - self.cart_x) * 0.25
            self.cart_y += (driver.y - self.cart_y) * 0.25
            if math.hypot(driver.x - 592, driver.y - 140) < 5:
                self.logs_in_cart = 0
                self.cart_cargo = "wood"
                self.cart_state = "descending_hill"
        elif self.cart_state == "descending_hill":
            set_route(driver, [(625, 162), (665, 188)])
            t = max(0.0, min(1.0, (188 - driver.y) / 48.0))
            driver.scale = 0.52 - t * 0.14
            self.cart_scale = driver.scale
            self.cart_x += (driver.x + 14 * self.cart_scale - self.cart_x) * 0.25
            self.cart_y += (driver.y - self.cart_y) * 0.25
            if math.hypot(driver.x - 665, driver.y - 188) < 5:
                driver.hidden = True
                self.cart_hidden = True
                self.forest_timer = 90
                self.cart_state = "in_forest_down"
        elif self.cart_state == "in_forest_down":
            self.forest_timer -= 1
            if self.forest_timer <= 0:
                driver.x, driver.y = 695.0, 222.0
                driver.scale = 1.0
                self.cart_scale = 1.0
                self.cart_x, self.cart_y = 709.0, 222.0
                driver.hidden = False
                self.cart_hidden = False
                self.cart_state = "to_shed"
        elif self.cart_state == "to_shed":
            set_route(driver, [(695, 298)])
            self.cart_x += (driver.x + 14 - self.cart_x) * 0.25
            self.cart_y += (driver.y - self.cart_y) * 0.25
            if math.hypot(driver.x - 695, driver.y - 298) < 8:
                self.cart_state = "idle"
        # 4. Boat carrying from house storage to the lake and rowing
        b1, b2 = villagers["walker_1"], villagers["walker_2"]
        if self.boat_state == "stored":
            self.boat_x, self.boat_y = 242.0, 240.0
            self.boat_state = "fetching"
        elif self.boat_state == "fetching":
            b1.hidden = False
            b2.hidden = False
            set_route(b1, [(230, 244)])
            set_route(b2, [(254, 244)])
            if math.hypot(b1.x - 230, b1.y - 244) < 5 and math.hypot(b2.x - 254, b2.y - 244) < 5:
                self.boat_state = "carrying"
        elif self.boat_state == "carrying":
            set_route(b1, [(262, 265)])
            set_route(b2, [(284, 265)])
            self.boat_x = (b1.x + b2.x) * 0.5
            self.boat_y = (b1.y + b2.y) * 0.5
            if math.hypot(b1.x - 262, b1.y - 265) < 5:
                b1.hidden = True
                b2.hidden = True
                self.boat_state = "water"
        elif self.boat_state == "water":
            self.boat_x = 377 + math.sin(tick * 0.009) * 58
            self.boat_y = 268 + math.cos(tick * 0.018) * 5
    def _update_mushroom_forager(self, villagers):
        # Handles mushroom regrowth and foraging trips on the distant forest hill.
        forager = villagers["extra_5"]
        idx = random.randrange(len(self.hill_mushrooms))
        mx, my, kind, active = self.hill_mushrooms[idx]
        if not active and random.random() < 0.015:
            self.hill_mushrooms[idx] = [mx, my, kind, True]
        ready_mushrooms = sum(1 for _, _, _, active in self.hill_mushrooms if active)
        if self.mushroom_state == "idle":
            forager.hidden = False
            forager.scale = 1.0
            forager.tool = "basket"
            set_route(forager, [(180, 248), (225, 248)])
            if ready_mushrooms >= 3:
                self.mushroom_state = "to_forest"
        elif self.mushroom_state == "to_forest":
            forager.hidden = False
            set_route(forager, [(225, 248), (225, 222)])
            if math.hypot(forager.x - 225, forager.y - 222) < 5:
                forager.hidden = True
                self.mushroom_timer = 60
                self.mushroom_state = "in_forest_up"
        elif self.mushroom_state == "in_forest_up":
            self.mushroom_timer -= 1
            if self.mushroom_timer <= 0:
                forager.x, forager.y = 140.0, 178.0
                forager.scale = 0.50
                forager.hidden = False
                self.mush_target_idx = 0
                self.mushroom_state = "picking"
        elif self.mushroom_state == "picking":
            forager.hidden = False
            mx, my, kind, active = self.hill_mushrooms[self.mush_target_idx]
            set_route(forager, [(mx, my + 2)])
            forager.scale = 0.45
            if math.hypot(forager.x - mx, forager.y - (my + 2)) < 4:
                self.hill_mushrooms[self.mush_target_idx] = [mx, my, kind, False]
                self.mush_target_idx += 1
                if self.mush_target_idx >= len(self.hill_mushrooms):
                    self.mushroom_state = "descending"
        elif self.mushroom_state == "descending":
            forager.hidden = False
            set_route(forager, [(125, 170), (145, 180)])
            if math.hypot(forager.x - 145, forager.y - 180) < 5:
                forager.hidden = True
                self.mushroom_timer = 60
                self.mushroom_state = "in_forest_down"
        elif self.mushroom_state == "in_forest_down":
            self.mushroom_timer -= 1
            if self.mushroom_timer <= 0:
                forager.x, forager.y = 225.0, 222.0
                forager.scale = 1.0
                forager.hidden = False
                self.mushroom_state = "to_village"
        elif self.mushroom_state == "to_village":
            forager.hidden = False
            set_route(forager, [(225, 248), (180, 248)])
            if math.hypot(forager.x - 180, forager.y - 248) < 6:
                self.mushroom_state = "idle"
    def _update_autumn(self, villagers, tick):
        self.autumn_weather_timer -= 1
        if self.autumn_weather_timer <= 0:
            if self.autumn_weather == "rain":
                self.autumn_weather = random.choice(("clear", "windy"))
                self.autumn_weather_timer = random.randint(700, 1100)
            else:
                self.autumn_weather = random.choices(("clear", "windy", "rain"), weights=(45, 35, 20)).pop()
                self.autumn_weather_timer = random.randint(420, 600) if self.autumn_weather == "rain" else random.randint(700, 1100)

            if self.autumn_weather == "windy":
                for _ in range(35):
                    self.fallen_leaves.append((
                        random.randint(40, 720), random.randint(245, 405),
                        random.choice([(225, 125, 35), (205, 65, 45), (240, 175, 45)])
                    ))
                self.leaf_piles.clear()
                self.raking_active = True
                villagers["janitor"].target_idx = 0
        janitor = villagers["janitor"]
        janitor.hidden = False
        if self.raking_active:
            janitor.tool = "rake"
            set_route(janitor, JANITOR_ROUTE)
            before = len(self.fallen_leaves)
            self.fallen_leaves = [
                (lx, ly, c) for lx, ly, c in self.fallen_leaves
                if math.hypot(lx - janitor.x, ly - janitor.y) > 55
            ]
            if before > len(self.fallen_leaves):
                self.raked_counter = getattr(self, "raked_counter", 0) + (before - len(self.fallen_leaves))
                if self.raked_counter >= 5 and len(self.leaf_piles) < 8:
                    self.raked_counter = 0
                    self.leaf_piles.append((int(janitor.x + 8), int(janitor.y)))
            end_x, end_y = JANITOR_ROUTE[-1]
            if janitor.target_idx == len(JANITOR_ROUTE) - 1 and math.hypot(janitor.x - end_x, janitor.y - end_y) < 8:
                self.raking_active = False
                janitor.tool = None
        else:
            janitor.tool = None
            set_route(janitor, list(VILLAGER_SPECS["janitor"]["route"]))
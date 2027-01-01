import random
import math

import Fun
import Bullets
import Particles
import Skills
import Items

from Entity import start_up_lag_handler



# ||THR-1's Assault||---------------------------------------------------------------------------------------------------
# |Gilgamesh|-----------------------------------------------------------------------------------------------------------
def gilgamesh_attack_1(self, entities, level):
    if start_up_lag_handler(self, 120, key="Startup lag sword"):
        self.free_var["Current sword attack"] = "Dual shot"
        self.draw_angle = 0
        self.draw_rotated_dist = 0
        self.weapon_draw_dist = 0
        return
    elif self.free_var["Startup lag sword"] % 40 == 0:
        Fun.play_sound("Gilgamesh Sword M")

        for x in range(3):
            angle = self.angle - 30 + 30 * x
            Bullets.spawn_bullet(
                self, entities,
                Bullets.Bullet,
                Fun.move_with_vel_angle(self.pos, 20, angle),
                angle,
                [4, 600, 4,
                 20 , {"Particle allowed": True,
                      "Burn chance": 0,
                      "Burn duration": 0,
                       "Damage type": "Fire",
                      "Colour": (25, 235, 25)
                      }])

    if self.free_var["Startup lag sword"] % 40 < 30:
        self.draw_angle += 3
        # self.draw_rotated_dist += 0.2
        self.weapon_draw_dist -= 0.4
    else:
        self.draw_angle -= 12
        self.weapon_draw_dist += 1.6


def gilgamesh_attack_2(self, entities, level):
    if start_up_lag_handler(self, 120, key="Startup lag sword"):
        self.free_var["Current sword attack"] = "Hose"
        self.draw_angle = 0
        self.draw_rotated_dist = 0
        self.weapon_draw_dist = 0
        return
    elif self.free_var["Startup lag sword"] % 40 == 0:
        Fun.play_sound("Gilgamesh Sword H")
        for x in range(2):
            angle = self.angle - 30 + 60 * x
            Bullets.spawn_bullet(
                self, entities,
                Bullets.Bullet,
                Fun.move_with_vel_angle(self.pos, 20, angle),
                angle,
                [4, 600, 4,
                 20 , {"Particle allowed": True,
                      "Burn chance": 0,
                      "Burn duration": 0,
                       "Damage type": "Fire",
                      "Colour": (25, 235, 25)
                      }])
    self.draw_angle = self.free_var["Startup lag sword"] * 3 * 3


def gilgamesh_attack_3(self, entities, level):
    if start_up_lag_handler(self, 120, key="Startup lag sword"):
        self.free_var["Current sword attack"] = "Trishot"
        self.draw_angle = 0
        self.draw_rotated_dist = 0
        self.weapon_draw_dist = 0
        return
    elif self.free_var["Startup lag sword"] % 3 == 0:
        for x in range(2):
            angle = self.angle + random.randint(-12, 12)
            Bullets.spawn_bullet(
                self, entities,
                Bullets.Bullet,
                Fun.move_with_vel_angle(self.pos, 20, angle),
                angle,
                [4, 600, 4,
                20 , {"Particle allowed": True,
                          "Burn chance": 0,
                          "Burn duration": 0,
                           "Damage type": "Fire",
                          "Colour": (25, 235, 25)
                          }])
    if self.free_var["Startup lag sword"] % 20 <= 15:
        self.weapon_draw_dist -= 24 / 15
        if self.free_var["Startup lag sword"] % 20 == 15:
            Fun.play_sound("Gilgamesh Sword L")
    else:
        self.weapon_draw_dist += 32 / 5
    self.draw_angle = math.sin(self.free_var["Startup lag sword"]//20) * 12


def gilgamesh_divorce_spiral(self, entities, level):
    if start_up_lag_handler(self, 72):
        self.no_shoot_state = 21
        self.free_var["Current attack"] = "Wall"
    elif self.free_var["Startup lag"] % 4 == 0:
        angle = self.angle + 10 * self.free_var["Startup lag"] // 2
        Bullets.spawn_bullet(
            self, entities,
            Bullets.Bullet,
            Fun.move_with_vel_angle(self.free_var["Pattern pos"], 20, angle),
            angle,
            [0.75, 600, 4,
            20 , {"Particle allowed": True,
                    "Burn chance": 0,
                    "Burn duration": 0,
                       "Damage type": "Fire",
                    "Colour": Fun.YELLOW_LIGHT
                    }])

    if self.free_var["Startup lag"] == 0:
        self.free_var["Pattern pos"] = self.pos.copy()


def gilgamesh_reverse_divorce_spiral(self, entities, level):
    if start_up_lag_handler(self, 72):
        self.no_shoot_state = 21
        self.free_var["Current attack"] = "Wall"
    elif self.free_var["Startup lag"] % 4 == 0:
        angle = self.angle - 19 * self.free_var["Startup lag"] // 2
        Bullets.spawn_bullet(
            self, entities,
            Bullets.Bullet,
            Fun.move_with_vel_angle(self.free_var["Pattern pos"], 20, angle),
            angle,
            [0.75, 600, 4,
            20 , {"Particle allowed": True,
                    "Burn chance": 0,
                    "Burn duration": 0,
                       "Damage type": "Fire",
                    "Colour": Fun.YELLOW_LIGHT
                    }])

    if self.free_var["Startup lag"] == 0:
        self.free_var["Pattern pos"] = self.pos.copy()


def gilgamesh_desert_flower(self, entities, level):
    if start_up_lag_handler(self, 72):
        self.no_shoot_state = 21
        self.free_var["Current attack"] = Fun.get_random_element_from_list(["Divorce Spiral", "Reverse Divorce Spiral"])
    elif self.free_var["Startup lag"] % 24 == 0:
        for x in range(6):
            angle = self.angle + 60 * x
            mod = self.free_var["Startup lag"] // 24 * self.free_var["Startup lag"] // 24 * 5
            for y in [mod, mod * -1]:
                Bullets.spawn_bullet(
                    self, entities,
                    Bullets.Bullet,
                    Fun.move_with_vel_angle(self.free_var["Pattern pos"], 20, angle + y),
                    angle,
                    [1.15, 600, 4,
                     20, {"Particle allowed": True,
                          "Burn chance": 0,
                          "Burn duration": 0,
                          "Damage type": "Fire",
                          "Colour": Fun.YELLOW_LIGHT
                          }])


    if self.free_var["Startup lag"] == 0:
        self.free_var["Pattern pos"] = self.pos.copy()


def gilgamesh_desert_dune(self, entities, level):
    if start_up_lag_handler(self, 72):
        self.no_shoot_state = 21
        self.free_var["Current attack"] = Fun.get_random_element_from_list(["Divorce Spiral", "Reverse Divorce Spiral"])
    elif self.free_var["Startup lag"] % 24 == 0:
        for x in range(6):
            angle = self.angle - 5 * self.free_var["Startup lag"] // 24 + 20 * x

            Bullets.spawn_bullet(
                self, entities,
                Bullets.Bullet,
                Fun.move_with_vel_angle(self.free_var["Pattern pos"], 20, angle),
                angle,
                [0.75, 600, 4,
                20 , {"Particle allowed": True,
                        "Burn chance": 0,
                        "Burn duration": 0,
                           "Damage type": "Fire",
                        "Colour": Fun.YELLOW_LIGHT
                        }])
            Bullets.spawn_bullet(
                self, entities,
                Bullets.Bullet,
                Fun.move_with_vel_angle(self.free_var["Pattern pos"], 20, angle - 180),
                angle - 180,
                [0.75, 600, 4,
                20 , {"Particle allowed": True,
                        "Burn chance": 0,
                        "Burn duration": 0,
                           "Damage type": "Fire",
                        "Colour": Fun.YELLOW_LIGHT
                        }])
    if self.free_var["Startup lag"] == 0:
        self.free_var["Pattern pos"] = self.pos.copy()


def gilgamesh_wall(self, entities, level):
    if start_up_lag_handler(self, 22):
        self.no_shoot_state = 0
        self.free_var["Current attack"] = Fun.get_random_element_from_list(["Desert dune", "Desert flower"])

        for x in range(32):
            angle = self.angle
            Bullets.spawn_bullet(
                self, entities,
                Bullets.BulletSlowing,
                Fun.move_with_vel_angle(Fun.move_with_vel_angle(self.free_var["Pattern pos"], random.uniform(-48, 48), angle + 90), 20, angle),
                angle,
                [6, 600, 8,
                 20 , {"Slowdown rate": random.random() * 0.2,
                       "Particle allowed": True,
                    "Burn chance": 0,
                    "Burn duration": 0,
                      "Colour": Fun.YELLOW_LIGHT
                      }])
    if self.free_var["Startup lag"] == 0:
        self.free_var["Pattern pos"] = self.pos.copy()


# |Fire Support Mech|---------------------------------------------------------------------------------------------------
def bloodhound_hadean_missile(self, entities, level):
    if start_up_lag_handler(self, 200):
        self.no_shoot_state = 10
        self.free_var["Current attack"] = Fun.get_random_element_from_list(["Minigun", "Blade", "Blade"])

    elif 30 <= self.free_var["Startup lag"] <= 190 and self.free_var["Startup lag"] % 10 == 0:
        if self.free_var["Startup lag"] % 40 == 0 and 40 < self.free_var["Startup lag"]:
            Fun.play_sound("Bloodhound And That", "Voice")

        # spawn fire
        angle = self.free_var["Mech"].mech_parts["Torso"]["Draw angle"] * -1 + self.free_var["Move angle"]
        Fun.play_sound("Mech Missile")
        Bullets.spawn_bullet(
            self, entities,
            Bullets.Missile,
            Fun.move_with_vel_angle(self.pos, -10, angle+20),
            angle + random.uniform(-20, 20),
            [2 + 3 * random.random(), 140, 4, 3, {"Targeting range": 512,
                                                  "Targeting angle": 60,
                                                  "Target": "players",
                                                  "Secondary explosion": {"Duration": 5,
                                                                          "Growth": 2,
                                                                          "Damage mod": 0.75}}])
    elif self.free_var["Startup lag"] == 29:
        Fun.play_sound("Bloodhound Take That", "Voice")
        for x in ["Side Boost L", "Side Boost R", "Side Boost L", "Side Boost R", "Side Boost L", "Side Boost R"]:
            self.free_var["Boost type"].append(x)


def bloodhound_lopolith_minigun(self, entities, level):
    animation = True
    if start_up_lag_handler(self, 240):
        self.no_shoot_state = 10
        self.free_var["Mech"].reset_animations()
        self.free_var["Current attack"] = Fun.get_random_element_from_list(["Canon", "Missile", "Missile"])
        animation = False

    elif 80 <= self.free_var["Startup lag"] < 230:
        if self.free_var["Startup lag"] == 80:
            self.free_var["Boost type"].append("Forward Boost")
        if self.free_var["Startup lag"] % 4 == 0:
            Fun.play_sound("Mech Minigun")

        # spawn fire
        angle = self.free_var["Mech"].mech_parts["Arm L"]["Draw angle"] * -1 + self.free_var["Move angle"]
        Bullets.spawn_bullet(
            self, entities,
            Bullets.Bullet,
            Fun.move_with_vel_angle(Fun.move_with_vel_angle(self.pos, -27, self.free_var["Move angle"] + 90 + self.free_var["Mech"].mech_parts["Torso"]["Draw angle"] * -1), 20, angle),
            angle + random.uniform(-2, 2),
            [7, 50, 2, 10, {"Piercing": True, "Smoke": False}])

    # if self.free_var["Startup lag"] == 1:
    if not self.free_var["Mech"].mech_animations["Torso"] and animation:
        # Load animations
        self.free_var["Mech"].mech_animations["Torso"].append({"Time": 60, "Angle Speed": 1.2})
        self.free_var["Mech"].mech_animations["Arm L"].append({"Time": 60, "Angle Speed": 1.2})

        self.free_var["Mech"].mech_animations["Torso"].append({"Time": 80, "Angle Speed": -1.2})
        self.free_var["Mech"].mech_animations["Arm L"].append({"Time": 80, "Angle Speed": -1.2})

        self.free_var["Mech"].mech_animations["Torso"].append({"Time": 40, "Angle Speed": 1.2})
        self.free_var["Mech"].mech_animations["Arm L"].append({"Time": 40, "Angle Speed": 1.2})

        self.free_var["Mech"].mech_animations["Torso"].append({"Time": 40, "Angle Speed": -1.2})
        self.free_var["Mech"].mech_animations["Arm L"].append({"Time": 40, "Angle Speed": -1.2})

        self.free_var["Mech"].mech_animations["Torso"].append({"Time": 20, "Angle Speed": 1.2})
        self.free_var["Mech"].mech_animations["Arm L"].append({"Time": 20, "Angle Speed": 1.2})


def bloodhound_magma_blade(self, entities, level):
    animation = True
    if start_up_lag_handler(self, 120):
        self.no_shoot_state = 10
        self.free_var["Mech"].reset_animations()
        self.free_var["Current attack"] = Fun.get_random_element_from_list(["Canon", "Canon", "Missile"])
        animation = False

    elif self.free_var["Startup lag"] == 80:
        Fun.play_sound("Bloodhound Burn", "Voice")

    elif 80 < self.free_var["Startup lag"] < 110:
        # spawn fire
        angle = self.free_var["Mech"].mech_parts["Arm R"]["Draw angle"] * -1 + self.free_var["Move angle"]
        Bullets.spawn_bullet(
            self, entities,
            Bullets.Napalm,
            Fun.move_with_vel_angle(Fun.move_with_vel_angle(self.pos, 40, self.free_var["Move angle"] + 90 + self.free_var["Mech"].mech_parts["Torso"]["Draw angle"] * -1), 10, angle),
            angle + random.uniform(-2, 2),
            [2 + 4 * random.random(), 180 + random.randint(0, 100), 14,
             20, {"Particle allowed": True,
                  "Burn chance": 0.8,
                  "Burn duration": 30,
                  "Colour": Fun.FIRE,
                  }])
    elif self.free_var["Startup lag"] == 70:
        Fun.play_sound("Magma Blade")

    # if self.free_var["Startup lag"] == 1:
    if not self.free_var["Mech"].mech_animations["Torso"] and animation:
        self.free_var["Boost type"].append(Fun.get_random_element_from_list(["Turn Boost L", "Turn Boost R"]))
        # Load animations
        self.free_var["Mech"].mech_animations["Torso"].append({"Time": 60, "Angle Speed": -1.2})
        self.free_var["Mech"].mech_animations["Arm R"].append({"Time": 60, "Angle Speed": -1.2})

        self.free_var["Mech"].mech_animations["Torso"].append({"Time": 40, "Angle Speed": 2.4})
        self.free_var["Mech"].mech_animations["Arm R"].append({"Time": 40, "Angle Speed": 2.4})

        self.free_var["Mech"].mech_animations["Torso"].append({"Time": 20, "Angle Speed": -1.2})
        self.free_var["Mech"].mech_animations["Arm R"].append({"Time": 20, "Angle Speed": -1.2})


def bloodhound_canon(self, entities, level):
    if start_up_lag_handler(self, 120):
        self.no_shoot_state = 10
        self.free_var["Current attack"] = Fun.get_random_element_from_list(["Minigun", "Minigun", "Blade"])
    elif self.free_var["Startup lag"] % 15 == 1:
        Fun.play_sound("Mech Cannon")
    elif self.free_var["Startup lag"] % 15 == 14:
        angle = self.free_var["Move angle"] + random.uniform(-25, 25)
        Bullets.spawn_bullet(
            self, entities,
            Bullets.Artillery,
            Fun.move_with_vel_angle(self.pos, self.free_var["Startup lag"] * 4, angle),
            angle,
            [2, 60, 50,
             30, {"Secondary explosion":{"Duration": 20, "Strength": 120, "Radius":64}, "Colour": Fun.DARK_RED, "Slowdown rate": 0.05}])
    elif self.free_var["Startup lag"] == 2:

        Fun.play_sound("Bloodhound Disappear", "Voice")
        self.free_var["Boost type"] = ["Backward Boost"]


def bloodhound_boost(self, entities, level):
    if not self.free_var["Boost type"]:
        return

    if start_up_lag_handler(self, 30, key="Startup lag boost"):
        self.free_var["Boost type"].pop(0)
        self.free_var["Turn speed"] = 2
        # self.free_var["Startup lag boost"] = -1
    elif self.free_var["Startup lag boost"] > 2:
        if "Turn" in self.free_var["Boost type"][0]:
            if self.free_var["Boost type"][0] == "Turn Boost L":
                self.input["Left"] = True
                self.input["Right"] = False
                side = 90
            if self.free_var["Boost type"][0] == "Turn Boost R":
                self.input["Left"] = False
                self.input["Right"] = True
                side = -90

            for y in range(4):
                angle = self.free_var["Move angle"] + side + random.uniform(-12.5, 12.5)
                entities["particles"].append(Particles.FireParticle(
                    Fun.move_with_vel_angle([self.pos[0], self.pos[1] + 28], random.uniform(7, 25), angle),
                    colour=Fun.FIRE))

            return
        self.input["Up"] = False
        self.input["Down"] = False
        self.input["Right"] = False
        self.input["Left"] = False
    elif self.free_var["Startup lag boost"] == 2:
        if "Turn" in self.free_var["Boost type"][0]:
            self.free_var["Turn speed"] = 6
            return
        Fun.play_sound("Mech Booster")  # Change sound
        side = {
            "Forward Boost": 0,
            "Side Boost R": 90,
            "Side Boost L": -90,
            "Backward Boost": 180,
        }[self.free_var["Boost type"][0]]
        self.vel = [0, 0]
        self.vel = Fun.move_with_vel_angle([0, 0], 25, side + self.free_var["Move angle"])

        # Boost effects
        if self.free_var["Boost type"][0] == "Backward Boost":
            for x in [33, -33]:
                for y in range(7):
                    angle = self.free_var["Move angle"] + x + random.uniform(-7.5, 7.5)
                    # entities["particles"].append(Particles.FireParticle(
                    #     Fun.move_with_vel_angle([self.pos[0], self.pos[1] + 28], random.uniform(6, 15), angle),
                    #     colour=Fun.FIRE))

                    entities["particles"].append(Particles.RandomParticle2(
                        Fun.move_with_vel_angle([self.pos[0], self.pos[1] + 28], random.uniform(6, 15), angle),
                        Fun.FIRE,
                        random.uniform(2, 4), 60, angle, size=random.randint(4, 8)))
            for x in range(9):
                angle = self.free_var["Move angle"] + side + random.uniform(80, 100) * [-1, 1][round(random.random())]
                entities["particles"].append(Particles.RandomParticle2(
                    Fun.move_with_vel_angle([self.pos[0], self.pos[1] + 28], random.uniform(6, 15), angle),
                    Fun.get_random_element_from_list([Fun.GRAY, Fun.LIGHT_GRAY, Fun.WHITE]),
                    random.uniform(3, 5), 35, angle, size=random.randint(3, 7)))
            return


        for y in range(14):
            angle = self.free_var["Move angle"] + side + random.uniform(-9.5, 9.5) + 180
            # entities["particles"].append(Particles.FireParticle(Fun.move_with_vel_angle([self.pos[0], self.pos[1] + 28], random.uniform(6, 15), angle), colour=Fun.FIRE))

            entities["particles"].append(Particles.RandomParticle2(
                Fun.move_with_vel_angle([self.pos[0], self.pos[1] + 28], random.uniform(6, 15), angle),
                Fun.FIRE,
                random.uniform(2, 4), 60, angle, size=random.randint(4, 8)))
        for x in range(9):
            angle = self.free_var["Move angle"] + side + random.uniform(80, 100) * [-1, 1][round(random.random())]
            entities["particles"].append(Particles.RandomParticle2(
                Fun.move_with_vel_angle([self.pos[0], self.pos[1] + 28], random.uniform(6, 15), angle),
                Fun.get_random_element_from_list([Fun.GRAY, Fun.LIGHT_GRAY, Fun.WHITE]),
                random.uniform(3, 5), 35, angle, size=random.randint(3, 7))
            # (Fun.move_with_vel_angle([self.pos[0], self.pos[1] + 28], random.uniform(6, 15), angle), colour=Fun.FIRE)
                                         )

# |Rigel|

def rigel_shoulder_bash(self, entities, level):
    animation = self.free_var["Startup lag"] <= 1
    if start_up_lag_handler(self, 60+80):
        self.free_var["Current attack"] = "Lance Swipe"
        self.free_var["Anti Missile Circus Spam"] = False
        animation = False
    elif self.free_var["Startup lag"] == 10:
        Fun.play_sound("Rigel Shoulder Bash")
        self.vel = Fun.move_with_vel_angle([0, 0], 35, self.free_var["Move angle"])


    if self.free_var["Startup lag"] > 10:
        if self.free_var["Startup lag"] % 3 == 0:
            pass
    damage = 40
    for e in entities["entities"]:
        if e == self: continue
        if self.collision_box.colliderect(e.collision_box):
            e.vel = Fun.move_with_vel_angle(e.vel, 2, Fun.angle_between(e.collision_box.center, self.pos))
            if e.team != self.team:
                Fun.damage_calculation(e, damage, "Melee", death_message="Tried to commit insurance fraud")

    self.input["Up"] = False
    self.input["Down"] = False
    self.input["Right"] = False
    self.input["Left"] = False

    if not self.free_var["Mech"].mech_animations["Torso"] and animation:
        self.free_var["Mech"].start_animation("Torso", 10, -80, 0)
        self.free_var["Mech"].start_animation("Arm R", 10, -20, 0)
        self.free_var["Mech"].start_animation("Torso", 130, -80, -80)
        self.free_var["Mech"].start_animation("Arm R", 130, -20, -20)


def rigel_lance_swipe(self, entities, level):
    animation = self.free_var["Startup lag"] <= 1
    if start_up_lag_handler(self, 20):
        self.free_var["Current attack"] = "Giga Thrust"

    angle = self.free_var["Mech"].mech_parts["Arm R"]["Draw angle"] * -1 + self.free_var["Move angle"]
    for x in range(2):
        Bullets.spawn_bullet(
            self, entities,
            Bullets.Bullet,
            Fun.move_with_vel_angle(Fun.move_with_vel_angle(self.pos, 40, self.free_var["Move angle"] + 90 +
                                                            self.free_var["Mech"].mech_parts["Torso"]["Draw angle"] * -1),
                                    10, angle),
            angle + random.uniform(-2, 2),
            [1 + 2 * random.random(), 180 + random.randint(0, 100), 4 + round(6 * random.random()),
             20, {"Colour": Fun.RIGEL_ENERGY}])
    if not self.free_var["Mech"].mech_animations["Torso"] and animation:
        Fun.play_sound("Rigel Lance Swipe")
        self.free_var["Mech"].start_animation("Torso", 20, 60, -80)
        self.free_var["Mech"].start_animation("Arm R", 20, 40, -20)


def rigel_giga_thrust(self, entities, level):
    animation = self.free_var["Startup lag"] <= 1
    if start_up_lag_handler(self, 200):
        self.free_var["Current attack"] = Fun.get_random_element_from_list(["Laser Barrage", "Plasma"])

        animation = False
    elif self.free_var["Startup lag"] == 1 and self.target and self.free_var["Phase"] == 2:
        self.free_var["Move angle"] = Fun.angle_between(self.target, self.pos) + random.uniform(-5, 5)    # Evil
    elif self.free_var["Startup lag"] == 15:
        # Boost effects
        for y in range(14):
            angle = self.free_var["Move angle"] + random.uniform(-33, 33)

            entities["particles"].append(Particles.RandomParticle2(
                Fun.move_with_vel_angle([self.pos[0], self.pos[1] + 28], random.uniform(6, 15), angle),
                Fun.RIGEL_ENERGY,
                random.uniform(10, 25), Fun.get_random_element_from_list([60, 90]), angle, size=random.randint(3, 6)))

        self.vel = Fun.move_with_vel_angle([0, 0], 35, self.free_var["Move angle"])

    elif 20 < self.free_var["Startup lag"] < 120:
        # entities["background particles"].append(Particles.LineParticle( self.pos, Fun.RED, 1, 48, self.free_var["Move angle"], 2, 0))
        mod = 120
        for e in entities["entities"]:
            if e == self:
                continue
            if Fun.check_point_in_cone(64, self.pos[0], self.pos[1], e.pos[0], e.pos[1], self.free_var["Move angle"], 33):
                if e.status["Stunned"] <= mod:
                    e.status["Stunned"] = mod
                Fun.damage_calculation(e, 30, "Melee", death_message="Skewered by the final boss")
                e.vel = Fun.move_with_vel_angle([0, 0], 7 * e.friction, self.free_var["Move angle"] + Fun.get_random_element_from_list([-33, 33]))

    if not self.free_var["Mech"].mech_animations["Torso"] and animation:
        Fun.play_sound("Rigel Giga Thrust")
        self.free_var["Mech"].start_animation("Torso", 20, -80, 60)
        self.free_var["Mech"].start_animation("Arm R", 20, 80, 40)
        self.free_var["Mech"].start_animation("Torso", 50, -80, -80)
        self.free_var["Mech"].start_animation("Arm R", 50, 80, 80)
        self.free_var["Mech"].start_animation("Torso", 50, 0, -80)
        self.free_var["Mech"].start_animation("Arm R", 50, 0, 80)
        self.free_var["Mech"].start_animation("Torso", 100, 0, 0)
        self.free_var["Mech"].start_animation("Arm R", 100, 0, 0)


def rigel_laser_barrage(self, entities, level):
    if start_up_lag_handler(self, 90):
        Fun.sounds_dict["Rigel Laser barrage"]["Sound"].fadeout(15)
        self.free_var["Current attack"] = Fun.get_random_element_from_list(["Missile Circus", "Raining Hell"])
        if  self.free_var["Anti Missile Circus Spam"]:
            self.free_var["Current attack"] = "Raining Hell"
    if self.free_var["Startup lag"] == 1:
        Fun.play_sound("Rigel Laser barrage")
        # Initialize the attack
        self.free_var["Pos history"] = {
                 "1": {"Target": None, "History": []},
                 "2": {"Target": None, "History": []},
                 "3": {"Target": None, "History": []},
             }
        count = 0
        for e in entities["entities"]:
            if self == e:
                continue
            self.free_var["Pos history"][f"{count+1}"]["Target"] = e
            self.free_var["Pos history"][f"{count+1}"]["History"].append(e.pos.copy())
            count += 1
            if count == 3:
                break

    else:
        for l in self.free_var["Pos history"]:
            if self.free_var["Pos history"][l]["Target"] is None:
                continue
            laser = self.free_var["Pos history"][l]      # {"Target": None, "History": []}
            laser["History"].append(laser["Target"].pos.copy())

            # Make laser
            # pos = [self.pos[0], self.pos[1] - 10 * int(l)]
            pos = self.free_var["Segments"][l]["Pos"]
            angle = Fun.angle_between(laser["History"][0], pos)
            self.free_var["Draw angle"] = angle
            dist = Fun.distance_between(pos, laser["History"][0]) - laser["Target"].thiccness//2
            Bullets.spawn_bullet(self, entities, Bullets.Laser, pos, angle, [0, 2, dist, 2, {"Colour": Fun.RIGEL_ENERGY}])
            self.free_var["Segments"][l]["Angle"] = angle
            entities["particles"].append(Particles.FireParticle(Fun.move_with_vel_angle(pos, dist, angle), colour=Fun.RIGEL_ENERGY))

            if len(laser["History"]) > self.free_var["History limit"]:
                laser["History"].pop(0)
            if len(laser["History"]) >= self.free_var["History limit"]:
                laser["History"].pop(0)


def rigel_plasma(self, entities, level):
    angle = self.free_var["Move angle"] - self.free_var["Mech"].mech_parts["Arm L"]["Draw angle"]
    b_pos = Fun.move_with_vel_angle([self.free_var["Segments"]["1"]["Pos"][0],
                                     self.free_var["Segments"]["1"]["Pos"][1]], 45, angle)

    if start_up_lag_handler(self, 90):
        # Shoot the bullet with tracking
        Fun.play_sound("Rigel Plasma Shoot")
        self.free_var["Current attack"] = Fun.get_random_element_from_list(["Missile Circus", "Raining Hell"])
        if self.free_var["Anti Missile Circus Spam"]:
            self.free_var["Current attack"] = "Raining Hell"
        duration = 240

        if self.free_var["Phase"] == 2:
            duration = 480
        Bullets.spawn_bullet(
            self, entities,
            Bullets.BulletHoming,
            b_pos,
            angle,
            [3, duration, 45, 60, {
                "Colour": Fun.RIGEL_ENERGY, "Targeting range": 1024, "Targeting angle": 360
            }])
    else:
        if self.free_var["Startup lag"] == 2:
            Fun.play_sound("Rigel Plasma")
        # Make bullet bigger
        Bullets.spawn_bullet(
            self, entities,
            Bullets.Bullet,
            b_pos,
            0,
            [0, 4, self.free_var["Startup lag"] / 2, 30, {"Piercing": True, "Colour": Fun.RIGEL_ENERGY}])
        # Segments point at it
        for l in self.free_var["Segments"]:
            self.free_var["Segments"][l]["Angle"] = {
                "1": angle - self.free_var["Startup lag"],
                "2": angle,
                "3": angle + self.free_var["Startup lag"]
            }[l]


def rigel_missile_circus(self, entities, level):
    animation = True
    if start_up_lag_handler(self, 30):
        self.free_var["Anti Missile Circus Spam"] = True
        self.free_var["Missile Circus"] = 120
        self.free_var["Current attack"] = "Shoulder Bash"
        if self.free_var["Phase"] == 2:
            self.free_var["Missile Circus"] *= 2
            self.free_var["Current attack"] = Fun.get_random_element_from_list(["Laser Barrage", "Shoulder Bash"])
        animation = False

    if not self.free_var["Mech"].mech_animations["Torso"] and animation:
        pass


def rigel_raining_hell(self, entities, level):
    self.free_var["Pos history"] = {
        "1": {"Target": None, "History": []},
        "2": {"Target": None, "History": []},
        "3": {"Target": None, "History": []},
    }
    animation = True
    if start_up_lag_handler(self, 61):
        self.free_var["Current attack"] = "Shoulder Bash"

    elif self.free_var["Startup lag"] == 1 and self.free_var["Phase"] == 2:
        self.free_var["Invert Raining Hell"] = random.random() < 0.25

    elif self.free_var["Startup lag"] == 20 and not self.free_var["Invert Raining Hell"] or self.free_var["Startup lag"] == 60 and self.free_var["Invert Raining Hell"]:
        Fun.play_sound("Mech Cannon")
        for x in range(8):
            pos = Fun.move_with_vel_angle(self.pos, 128, x * 45)
            Bullets.spawn_bullet(
                    self, entities, Bullets.Artillery, pos, 0,
                    [0, 60, 48, 50, {"Secondary explosion":{"Duration": 20, "Strength": 120, "Radius":64}, "Colour": Fun.DARK_RED, "Slowdown rate": 0.05}])
    elif self.free_var["Startup lag"] == 40 and not self.free_var["Invert Raining Hell"] or self.free_var["Startup lag"] == 40 and self.free_var["Invert Raining Hell"]:
        Fun.play_sound("Mech Cannon")
        for x in range(16):
            pos = Fun.move_with_vel_angle(self.pos, 128 * 2, x * 22.5 + 11.5)
            Bullets.spawn_bullet(
                    self, entities, Bullets.Artillery, pos, 0,
                    [0, 60, 48, 50, {"Secondary explosion":{"Duration": 20, "Strength": 120, "Radius":64}, "Colour": Fun.DARK_RED, "Slowdown rate": 0.05}])
    elif self.free_var["Startup lag"] == 60 and not self.free_var["Invert Raining Hell"] or self.free_var["Startup lag"] == 20 and self.free_var["Invert Raining Hell"]:
        Fun.play_sound("Mech Cannon")
        for x in range(24):
            pos = Fun.move_with_vel_angle(self.pos, 128 * 3, x * 15)
            Bullets.spawn_bullet(
                    self, entities, Bullets.Artillery, pos, 0,
                [0, 60, 48, 50,
                 {"Secondary explosion": {"Duration": 20, "Strength": 120, "Radius": 64}, "Colour": Fun.DARK_RED,
                  "Slowdown rate": 0.05}])

# Curtis
def curtis_buckshot(self, entities, level):
    if start_up_lag_handler(self, 30):
        angle = self.aim_angle
        pos = Fun.move_with_vel_angle(self.pos, 10, self.aim_angle)
        Fun.play_sound("Rifle 2")
        for b in range(32):
            Bullets.spawn_bullet(
                self, entities,
                Bullets.Bullet,
                Fun.move_with_vel_angle(pos, -64 + b * 4, angle + 90),
                angle + random.uniform(-2, 2),
                [4 + 3.5 * random.random(), 120, 4, 10, {'Colour': Fun.ORANGE}])
        self.free_var["Current attack"] = Fun.get_random_element_from_list(["Burst Ricochet", "Burst Long"])
        Fun.play_sound("Shotgun 2 Shooting")
    elif self.free_var["Startup lag"] == 1:
        Fun.play_sound("Shotgun 1 Pump")


def curtis_slug(self, entities, level):
    if start_up_lag_handler(self, 30):
        self.free_var["Current attack"] = Fun.get_random_element_from_list(["Burst Ricochet", "Burst Long"])

        angle = self.aim_angle
        pos = Fun.move_with_vel_angle(self.pos, 10, self.aim_angle)
        Bullets.spawn_bullet(
            self, entities,
            Bullets.Bullet,
            pos,
            angle,
            [8, 60, 9, 30, {'Colour': Fun.ORANGE}])
        for b in range(32):
            Bullets.spawn_bullet(
                self, entities,
                Bullets.Bullet,
                [pos[0], pos[1]],
                angle + random.uniform(-25, 25),
                [4 + 3.5 * random.random(), 60, 1 + 3 * random.random(), 10,
                 {'Colour': Fun.ORANGE, "Particle allowed": b % 3 == 0, "Burn chance": 0.25, "Burn duration": 30}])
        Fun.play_sound("Shotgun 2 Shooting")
    elif self.free_var["Startup lag"] == 1:
        Fun.play_sound("Shotgun 1 Pump")


def curtis_burst_ricochet(self, entities, level):
    if start_up_lag_handler(self, 61):
        self.free_var["Current attack"] = Fun.get_random_element_from_list(["Flower Volley", "Inverted Flower Volley"])

    elif self.free_var["Startup lag"] % 20 == 0:

        pos = Fun.move_with_vel_angle(self.pos, 10, self.aim_angle)
        Bullets.spawn_bullet(
            self, entities,
            Bullets.Bullet,
            pos,
            self.aim_angle + random.uniform(-4, 4),
            [11.4, 200, 5, 35, {"Piercing": True, "Smoke": False}])
        entities["bullets"][-1].wall_physics = Bullets.base_grenade_wall_hit
        Fun.play_sound("Rifle 1 Shooting")


def curtis_burst_long(self, entities, level):
    if start_up_lag_handler(self, 141):
        self.free_var["Current attack"] = Fun.get_random_element_from_list(["Flower Volley", "Inverted Flower Volley"])

    elif self.free_var["Startup lag"] % 10 == 0:

        pos = Fun.move_with_vel_angle(self.pos, 10, self.aim_angle)
        Bullets.spawn_bullet(
            self, entities,
            Bullets.Bullet,
            pos,
            self.aim_angle + random.uniform(-14, 14),
            [11.4, 200, 5, 35, {"Piercing": True, "Smoke": False}])
        Fun.play_sound("Rifle 1 Shooting")


def curtis_flower_volley(self, entities, level):
    # War == Left
    # Peace == Right
    if start_up_lag_handler(self, 20 + 70 + 1):
        self.free_var["Current attack"] = Fun.get_random_element_from_list(["Buckshot", "Slug"])
    elif self.free_var["Startup lag"] > 20:
        temp = self.free_var["Startup lag"] - 20
        if temp % 5 == 0:
            self.weapon.free_var["Peace angle"] += 10
            self.weapon.free_var["War angle"] -= 10

            bullet_info = [5, 200, 4, 20, {"Piercing": True, "Smoke": False}]

            pos = Fun.move_with_vel_angle(self.pos, 7, self.weapon.free_var["War angle"])
            Bullets.spawn_bullet(
                self, entities, Bullets.Bullet, pos, self.weapon.free_var["War angle"], bullet_info)
            pos = Fun.move_with_vel_angle(self.pos, 7, self.weapon.free_var["Peace angle"])
            Bullets.spawn_bullet(
                self, entities, Bullets.Bullet, pos, self.weapon.free_var["Peace angle"], bullet_info)

            Fun.play_sound("Rifle", "SFX")
    else:
        self.weapon.free_var["War angle"] = self.aim_angle + 30
        self.weapon.free_var["Peace angle"] = self.aim_angle - 30


def curtis_inverted_flower_volley(self, entities, bullets):
    if start_up_lag_handler(self, 20 + 70 + 1):
        self.free_var["Current attack"] = Fun.get_random_element_from_list(["Buckshot", "Slug"])
    elif self.free_var["Startup lag"] > 20:
        temp = self.free_var["Startup lag"] - 20
        if temp % 10 == 0:
            self.weapon.free_var["Peace angle"] -= 20
            self.weapon.free_var["War angle"] += 20

            bullet_info = [5, 200, 4, 20, {"Piercing": True, "Smoke": False}]

            pos = Fun.move_with_vel_angle(self.pos, 7, self.weapon.free_var["War angle"])
            Bullets.spawn_bullet(
                self, entities, Bullets.Bullet, pos, self.weapon.free_var["War angle"], bullet_info)
            entities["bullets"][-1].wall_physics = Bullets.base_grenade_wall_hit

            pos = Fun.move_with_vel_angle(self.pos, 7, self.weapon.free_var["Peace angle"])
            Bullets.spawn_bullet(
                self, entities, Bullets.Bullet, pos, self.weapon.free_var["Peace angle"], bullet_info)
            entities["bullets"][-1].wall_physics = Bullets.base_grenade_wall_hit

            Fun.play_sound("Rifle", "SFX")
    else:
        self.weapon.free_var["War angle"] = self.aim_angle + 30
        self.weapon.free_var["Peace angle"] = self.aim_angle - 30


# |No Name TSS Bosses|--------------------------------------------------------------------------------------------------
def kid_bouncing(self, entities, level):
    self.free_var["Bonce mechanic"]["Timer"] = 1200
    self.free_var["Bonce mechanic"]["Angle"] = self.angle
    self.free_var["Bonce mechanic"]["Wall bump"] = 0
    self.weapon.ammo -= 1

    Bullets.spawn_bullet(
        self, entities, Bullets.ExplosionSecondary,
        [self.pos[0], self.pos[1]], 0, [0, 0, 16, 10, {"Duration": 10,
                        "Growth": 3,
                        "Damage mod": 1}])


def kid_pattern_1(self, entities, level):
    Fun.play_sound("Rifle", "SFX")
    start_pos = Fun.move_with_vel_angle(self.pos, 20, self.aim_angle)
    for count, bullet_pos_mod in enumerate([
        [20, self.aim_angle - 75],
        [10, self.aim_angle - 60],
        [20, self.aim_angle - 45],
        [10, self.aim_angle - 30],
        [20, self.aim_angle - 15],
        [10, self.aim_angle],
        [20, self.aim_angle + 15],
        [10, self.aim_angle + 30],
        [20, self.aim_angle + 45],
        [10, self.aim_angle + 60],
        [20, self.aim_angle + 75],
    ]):
        Bullets.spawn_bullet(
            self, entities, Bullets.Bullet,
            Fun.move_with_vel_angle(start_pos, bullet_pos_mod[0], bullet_pos_mod[1]),
            bullet_pos_mod[1],
            self.weapon.bullet_info)

    self.no_shoot_state = self.weapon.fire_rate
    self.weapon.ammo -= 1


def kid_pattern_2(self, entities, level):
    Fun.play_sound("Rifle 2", "SFX")
    start_pos = Fun.move_with_vel_angle(self.pos, 20, self.aim_angle)
    for count, bullet_pos_mod in enumerate([
        [10, self.aim_angle - 40],
        [10, self.aim_angle - 20],
        [10, self.aim_angle],
        [10, self.aim_angle + 20],
        [10, self.aim_angle + 40],
    ]):
        Bullets.spawn_bullet(
            self, entities, Bullets.Bullet,
            Fun.move_with_vel_angle(start_pos, bullet_pos_mod[0], bullet_pos_mod[1]),
            bullet_pos_mod[1],
            self.weapon.bullet_info)
        entities["bullets"][-1].radius *= 2
        entities["bullets"][-1].speed *= 1.7

    self.no_shoot_state = self.weapon.fire_rate
    self.weapon.ammo -= 1



def heaviest_long_burst(self, entities, level):
    if start_up_lag_handler(self, self.weapon.fire_rate * 20):
        # End the attack
        self.free_var["Next attack"] = ["Long Burst", "Short Burst", "Short Burst"][random.randint(0, 2)]
        self.no_shoot_state = 20
        self.free_var["Burst count"] += 1

        if self.free_var["Burst count"] % 7 == 0:
            self.free_var["Next attack"] = "Grenades"
        if self.name == "Heaviest Trooper, again":
            self.vel = Fun.move_with_vel_angle([0, 0], 10, self.angle)
            if random.random() < 0.4:
                self.free_var["Next attack"] = "Phase 2 Burst"
    else:
        temp = self.free_var["Startup lag"]
        if temp % (self.weapon.fire_rate * 2) == 0:
            value = [3, -6, 9, -12, 15, -18, 21, -24, 27, -30][temp // self.weapon.fire_rate // 2 - 1]
            self.free_var["Gun angles"]["Left"] += value
            self.free_var["Gun angles"]["Right"] -= value

            bullet_info = self.weapon.bullet_info
            for x in ["Left", "Right"]:
                pos = Fun.move_with_vel_angle(self.pos, 7, self.free_var["Gun angles"][x])
                Bullets.spawn_bullet(
                    self, entities, Bullets.Bullet, pos, self.free_var["Gun angles"][x],
                    bullet_info)

            Fun.play_sound(self.weapon.gunshot_sound, "SFX")
    #


def heaviest_short_burst(self, entities, level):
    if start_up_lag_handler(self, self.weapon.fire_rate * 12):
        # End the attack
        self.free_var["Next attack"] = ["Long Burst", "Long Burst", "Short Burst"][random.randint(0, 2)]
        self.no_shoot_state = 20
        self.free_var["Burst count"] += 1

        if self.free_var["Burst count"] % 7 == 0:
            self.free_var["Next attack"] = "Grenades"
        if self.name == "Heaviest Trooper, again":
            self.vel = Fun.move_with_vel_angle([0, 0], 10, self.angle)
            if random.random() < 0.4:
                self.free_var["Next attack"] = "Phase 2 Burst"
    else:
        temp = self.free_var["Startup lag"]
        if temp % (self.weapon.fire_rate * 3) == 0:
            value = [-10, 10, 10, 10][temp // self.weapon.fire_rate // 3 - 1]
            self.free_var["Gun angles"]["Left"] -= value
            self.free_var["Gun angles"]["Right"] += value

            bullet_info = self.weapon.bullet_info
            for x in ["Left", "Right"]:
                pos = Fun.move_with_vel_angle(self.pos, 7, self.free_var["Gun angles"][x])

                Bullets.spawn_bullet(
                    self, entities, Bullets.Bullet, pos, self.free_var["Gun angles"][x],
                    bullet_info)
            Fun.play_sound(self.weapon.gunshot_sound, "SFX")


def heaviest_phase_2_burst(self, entities, level):
    if start_up_lag_handler(self, self.weapon.fire_rate * 90):
        # End the attack
        self.free_var["Next attack"] = ["Long Burst", "Short Burst", "Short Burst"][random.randint(0, 2)]
        self.no_shoot_state = 20
        self.free_var["Burst count"] += 1

        if self.free_var["Burst count"] % 7 == 0:
            self.free_var["Next attack"] = "Grenades"
    else:
        self.free_var["Next attack"] = "Phase 2 Burst"
        temp = self.free_var["Startup lag"]
        if temp % (self.weapon.fire_rate * 2) == 0:
            value = [
                45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45,
                45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45,
                45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45,
                45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45, 45,
            ][temp // self.weapon.fire_rate // 2 - 1]

            self.free_var["Gun angles"]["Left"] += value
            self.free_var["Gun angles"]["Right"] -= value

            bullet_info = self.weapon.bullet_info
            for x in ["Left", "Right"]:
                pos = Fun.move_with_vel_angle(self.pos, 7, self.free_var["Gun angles"][x])
                Bullets.spawn_bullet(
                    self, entities, Bullets.Bullet, pos, self.free_var["Gun angles"][x],
                    bullet_info)

            Fun.play_sound(self.weapon.gunshot_sound, "SFX")
    #


def heaviest_kick(self, entities, level):
    self.free_var["Next attack"] = ["Long Burst", "Short Burst"][random.randint(0, 1)]
    self.no_shoot_state = 20

    pos = Fun.move_with_vel_angle(self.pos, 20, self.angle)
    Fun.play_sound("Hitting 2", "SFX")
    self.kicking = True
    self.no_shoot_state += 15
    boost_vel = 4

    self.vel = Fun.move_with_vel_angle(self.vel, boost_vel, self.angle)
    # Visual effect
    for x in range(4):
        angle = self.angle - 15 - 3.25 * 2 + x * 7.5 * 2
        entities["particles"].append(
            Particles.RandomParticle2(
                Fun.move_with_vel_angle([pos[0], pos[1]], 4, angle), Fun.RED, 3, 8, angle))

    Bullets.spawn_bullet(
        self, entities, Bullets.Melee, pos, self.angle,
        [0, 1, 25, 5, {"Always Counter": True}])

    bullet = entities["bullets"][-1]
    bullet.wall_physics = Fun.none
    self.free_var["Burst count"] += 1


def heaviest_grenades(self, entities, level):
    entities["particles"].append(Particles.GrowingCircle(self.pos, Fun.RED, 0, 1, self.free_var['Startup lag'] * 2, 5))
    if start_up_lag_handler(self, 60):
        for x in range(2):
            Bullets.spawn_bullet(
                self, entities, Bullets.Melee, [self.pos[0], self.pos[1]], self.aim_angle + random.randint(-30, 30),
                [4, 100, 4, 20, {"Shrapnel": {"Amount of Bullets": 16,
                                              "Speed": 4.4, "Duration": 160, "Radius": 8,
                                              "Damage": 10,
                                              "Bullet property": {"Piercing": True, "Smoke": False}
                                              }}])
        self.no_shoot_state = 90
        Fun.play_sound("Attack big", "SFX")
        self.free_var["Next attack"] = ["Long Burst", "Short Burst"][random.randint(0, 1)]
    # elif self.free_var['Startup lag'] == 1:



def betelgeuse_sword_swarm(self, entities, bullets, cooldown_key="Startup lag 1"):
    # Sword swarm
    #   summons multiple homing swords around Betelgeuse
    if self.free_var[cooldown_key] % 10 == 0:
        Fun.play_sound("Betel 4")
        mod = self.free_var[cooldown_key]
        bullets["players"].append(Bullets.HomingSword(
            Fun.move_with_vel_angle(self.pos, 50, mod * 3), mod * 3,
            [13, 250, 30, 10,
             {"Swing Speed": 0, "Swing Limit": [], "Targeting range": 750, "Targeting time": 100,
              "Target": "players", "Colour": Fun.LIGHT_TEAL }]))

    if start_up_lag_handler(self, 120, key=cooldown_key):
        self.free_var["Cooldown"][cooldown_key] += [20, 90, 150][len(self.health_bars)]
        mod = 2
        if len(self.health_bars) < 2:
            mod = 4
        self.free_var["Current attack"][cooldown_key] = [
            "Bullet typhoon", "Laser swipe", "Seeker bullet",
            "Burning bullet",  "Constellation"
        ][random.randint(0, mod)]
    #


def betelgeuse_bullet_typhoon(self, entities, bullets, cooldown_key="Startup lag 1"):
    # Bullet typhoon
    #   shoot lots of bullets over time, the angle of the next bullets will be that of the precedent
    #   bullet + 5
    if self.free_var[cooldown_key] % 10 == 0:
        Fun.play_sound("Betel 3")
        for x in [0, 120, 240]:
            angle = x + (self.free_var[cooldown_key] * {"Startup lag 1": 1, "Startup lag 2": -1}[cooldown_key])

            pos = self.pos
            info = [1.5, 500, 5, 10, {"Piercing": False, "Smoke": False, "Colour": Fun.DARK_TEAL}]
            bullets["players"].append(Bullets.Bullet([pos[0], pos[1]], angle, info))

    if start_up_lag_handler(self, 180, key=cooldown_key):
        self.free_var["Cooldown"][cooldown_key] += [20, 90, 150][len(self.health_bars)]
        mod = 2
        if len(self.health_bars) < 2:
            mod = 4
        self.free_var["Current attack"][cooldown_key] = [
            "Sword swarm", "Laser swipe", "Seeker bullet",
            "Burning bullet",  "Constellation"
        ][random.randint(0, mod)]
    #


def betelgeuse_laser_swipe(self, entities, bullets, cooldown_key="Startup lag 1"):
    # Laser swipe
    #   Spawn laser that turns
    if self.free_var[cooldown_key] % 30 == 0:
        dist = 196
        duration = 240
        # "angle rate"
        info = [0, duration, 0, 5, {
            "Colour": Fun.LIGHT_TEAL, "Growth": 2,
            "Bullet mod": [
                {"angle rate": 0.5 * {"Startup lag 1": 1, "Startup lag 2": -1}[cooldown_key], "Interval": 1},
                {"Growth": 0, "Target time": duration - 60}
            ]}]
        for x in range(2):
            angle = self.aim_angle
            bullets["players"].append(
                Bullets.LaserDanmaku2(Fun.move_with_vel_angle(self.pos, dist, angle), angle + 180 * x, info))
        Fun.play_sound("Betel 2")

    if start_up_lag_handler(self, 120, key=cooldown_key):
        self.free_var["Cooldown"][cooldown_key] += [20, 90, 150][len(self.health_bars)]
        mod = 2
        if len(self.health_bars) < 2:
            mod = 4
        self.free_var["Current attack"][cooldown_key] = [
            "Bullet typhoon", "Sword swarm", "Seeker bullet",
            "Burning bullet",  "Constellation"
        ][random.randint(0, mod)]
    #


def betelgeuse_seeker_bullet(self, entities, bullets, cooldown_key="Startup lag 1"):
    # Seeker bullet
    #   Shoot bullets in a circle, after a delay all bullets toward the player
    if start_up_lag_handler(self, 60, key=cooldown_key):
        duration = 450
        info = [4, duration, 8, 10, {"Colour": Fun.LIGHT_TEAL, "Bullet mod": [{"angle": "Player",
                                                                                "Target time": duration - 80}]}]
        for x in range(18):
            angle = 20 * x
            bullets["players"].append(Bullets.BulletDanmaku2([self.pos[0], self.pos[1]], angle, info))
        Fun.play_sound("Betel 6")
        self.free_var["Cooldown"][cooldown_key] += [20, 90, 150][len(self.health_bars)]
        mod = 2
        if len(self.health_bars) < 2:
            mod = 4
        self.free_var["Current attack"][cooldown_key] = ["Bullet typhoon", "Laser swipe", "Sword swarm",
                                                         "Burning bullet",  "Constellation"][random.randint(0, mod)]
    #


def betelgeuse_burning_comet(self, entities, bullets, cooldown_key="Startup lag 1"):
    # Burning Comet
    #   Make a bunch of projectiles orbit Betelgeuse, after a bit all the projectiles are launch toward the player
    if start_up_lag_handler(self, 120, key=cooldown_key):
        duration = 600
        for x in range(8):
            angle = self.angle - 180 + (45 * x * {"Startup lag 1": 1, "Startup lag 2": -1}[cooldown_key])
            info = [0, duration, 8, 15, {
                "Rotation radius": 8, "Rotation angle start": angle, "Rotation deviation": 1,
                "Rotation growth": 1, "Colour": Fun.TEAL,
                "Bullet mod": [
                    {"angle": "Player", "speed": 2, "Target time": duration - 120},
                    {"Rotation growth": 0, "Target time": duration - 50},
                ]
            }]
            bullets["players"].append(Bullets.BulletDanmaku3(self.pos, angle, info))

        #
        self.free_var["Cooldown"][cooldown_key] += [20, 90, 150][len(self.health_bars)]
        mod = 2
        if len(self.health_bars) < 2:
            mod = 4
        self.free_var["Current attack"][cooldown_key] = [
            "Bullet typhoon", "Laser swipe", "Seeker bullet",
            "Sword swarm",  "Constellation"
        ][random.randint(0, mod)]
        Fun.play_sound("Betel 5")
    #


def betelgeuse_constellation(self, entities, bullets, cooldown_key="Startup lag 1"):
    # Constellation
    #               Shoots lots of bullets who slow-downs in a wave pattern, 3 circles
    if start_up_lag_handler(self, 120, key=cooldown_key):
        self.free_var["Cooldown"][cooldown_key] += [20, 90, 150][len(self.health_bars)]
        for wave in [1, 0.5]:
            for x in range(18):
                angle = x * 20 + 10 * wave
                slowdown = (0.005 * (x % 3 + 1)) * wave
                info = [1.5, 500 - random.randint(0, 60), 5, 10,
                        {"Piercing": False, "Smoke": False, "Colour": Fun.DARK_TEAL, "Slowdown rate": slowdown}]
                bullets["players"].append(Bullets.BulletSlowing([self.pos[0], self.pos[1]], angle, info))
        Fun.play_sound("Betel 1")
        mod = 2
        if len(self.health_bars) < 2:
            mod = 4
        self.free_var["Current attack"][cooldown_key] = [
            "Bullet typhoon", "Laser swipe", "Seeker bullet",
            "Burning bullet",  "Sword swarm"
        ][random.randint(0, mod)]
    #


def magician_power_grid(self, entities, level):
    base_pos = Fun.move_with_vel_angle(self.pos, 90, self.angle - 180)
    for y in [90, -90]:
        mod_pos = [base_pos[0], base_pos[1]]
        mod_pos = Fun.move_with_vel_angle(mod_pos, 20, self.angle + y)
        for x in range(6):
            entities["particles"].append(
                Particles.LineParticle(mod_pos, Fun.RED, 1, 3 * self.free_var['Startup lag'], self.angle, width=2))

            mod_pos = Fun.move_with_vel_angle(mod_pos, 40, self.angle + y)
    if start_up_lag_handler(self, 120):

        Fun.play_sound("Magician 2", "SFX")
        for y in [90, -90]:
            mod_pos = [base_pos[0], base_pos[1]]
            mod_pos = Fun.move_with_vel_angle(mod_pos, -20, self.angle + y)
            for x in range(6):
                Bullets.spawn_bullet(
                    self, entities, Bullets.Electric, mod_pos, self.angle,
                    [0, 60, 50, 15, {"Angle modifier": 5,
                                     "Colour": Fun.AMBER_LIGHT}])
                mod_pos = Fun.move_with_vel_angle(mod_pos, 40, self.angle + y)

        self.free_var["Last used"] = "Power Grid"
        self.no_shoot_state = 40 + len(self.health_bars) * 60
    #


def magician_electric_eye(self, entities, level):
    # aoe around the user
    if start_up_lag_handler(self, 60):
        for x in range(6):
            Bullets.spawn_bullet(
                self, entities, Bullets.SplittingElectric, [self.pos[0], self.pos[1]], self.angle + 360 / 6 * x,
                [0, 33, 10, 15,
                 {"Angle modifier": 15,
                  "Split rate": 1,
                  "Target": "players",
                  "Colour": Fun.AMBER_LIGHT}])
        # Fun.play_sound("Skill 6", "SFX")
        self.free_var["Last used"] = "Electric Eye"
        self.no_shoot_state = len(self.health_bars) * 7
        Fun.play_sound("Magician 2", "SFX")
    elif self.free_var['Startup lag'] == 1:
        entities["particles"].append(Particles.GrowingCircle(self.pos, Fun.AMBER_LIGHT, 2.5333333333333333333333333333333, 60,
                                                       1, 5))
    #


def magician_thunderstruck(self, entities, level):
    if start_up_lag_handler(self, 2):
        Items.spawn_item(entities, "Thunderstruck",
                   [self.free_var["Slide Target"][0], self.free_var["Slide Target"][1]], self=self)

        # Fun.play_sound("Electricity 2", "SFX")
        self.free_var["Last used"] = "Thunderstruck"
        self.no_shoot_state = len(self.health_bars) * 40
    #


def magician_ride_the_lightning(self, entities, level):
    # Shoots a homing projectile
    entities["particles"].append(Particles.LineParticle(self.pos, Fun.RED, 1, 125, self.angle))
    if start_up_lag_handler(self, 90):
        for x in range(30):
            Bullets.spawn_bullet(
                self, entities, Bullets.HomingElectric, [self.pos[0], self.pos[1]],
                                 self.angle,
                [0, 45, 20, 15,
                 {"Angle modifier": 20,
                  "Target": "players",
                  "Targeting range": 125,
                  "Colour": Fun.AMBER_LIGHT}])

        Fun.play_sound("Magician 1", "SFX")
        # Slide part
        dist = Fun.distance_between(self.free_var["Slide Target"], self.pos) * 3 / 44 * self.friction
        temp_angle = Fun.angle_between(self.free_var["Slide Target"], self.pos)

        # Make
        self.vel[0] -= dist * math.cos(temp_angle * math.pi / 180)
        self.vel[1] -= dist * math.sin(temp_angle * math.pi / 180)

        self.no_shoot_state = 70 - 23 + len(self.health_bars) * 23
        self.status["Forced Slide"] += 44

        # Fun.play_sound("Electricity 1", "SFX")
        self.free_var["Last used"] = "Ride the Lightning"
    #


def magician_ac(self, entities, level):
    # Something with sliding
    entities["particles"].append(Particles.LineParticle(self.pos, Fun.RED, 1, 2 * self.free_var['Startup lag'], self.angle))
    if start_up_lag_handler(self, 90):
        for x in range(15):
            Bullets.spawn_bullet(
                self, entities, Bullets.Electric, [self.pos[0], self.pos[1]],
                                 self.angle,
                [0, 60, 20 + random.randint(-10, 10), 15,
                 {"Angle modifier": 20,
                  "Colour": Fun.AMBER_LIGHT}])
        Fun.play_sound("Magician 4", "SFX")
        self.free_var["Last used"] = "AC"
        # self.no_shoot_state = 80
    #


def magician_dc(self, entities, level):
    # Electric shotgun
    if start_up_lag_handler(self, 1):
        for x in range(5):
            Bullets.spawn_bullet(
                self, entities, Bullets.SplittingElectric, [self.pos[0], self.pos[1]],
                                 self.angle,
                [0, 45, 5 * (x + 1), 15,
                 {"Angle modifier": 10,
                  "Split rate": 1,
                  "Target": "players",
                  "Colour": Fun.AMBER_LIGHT}])

        self.free_var["Last used"] = "DC"
        self.no_shoot_state = 40 + len(self.health_bars) * 80
        Fun.play_sound("Magician 5", "SFX")
    #


#
def wheel_shooting(self, entities, level):
    if Fun.jam_manager(self, self.weapon):
        return True
    else:
        # Gunshot sound
        self.shoot_bullet(entities, level)
    return False


def wheel_get_buff_1(self, entities, level):
    [Skills.wof_0, Skills.wof_1, Skills.wof_2, Skills.wof_3, Skills.wof_4,
     Skills.wof_5, Skills.wof_6, Skills.wof_7, Skills.wof_8
     ][random.randint(0, 8)](self, None, entities, level)
    Fun.play_sound("Skill 2", "SFX")


def wheel_get_buff_2(self, entities, level):
    [Skills.wof_0, Skills.wof_1, Skills.wof_2, Skills.wof_3, Skills.wof_4,
     Skills.wof_5, Skills.wof_6, Skills.wof_7, Skills.wof_8, Skills.wof_9
     ][random.randint(0, 9)](self, None, entities, level)
    if self.weapon.name == "Lucky Luty":
        [Skills.wof_0, Skills.wof_1, Skills.wof_2, Skills.wof_3, Skills.wof_4,
         Skills.wof_5, Skills.wof_6, Skills.wof_7, Skills.wof_8, Skills.wof_9
         ][random.randint(0, 9)](self, None, entities, level)
        Fun.play_sound("Skill 1", "SFX")
    else:
        Fun.play_sound("Skill 2", "SFX")


def wheel_slide(self, entities, level):
    if start_up_lag_handler(self, 180):
        self.status["Forced Slide"] = 180

        Bullets.spawn_bullet(
            self, entities, Bullets.ExplosionSecondary, Fun.move_with_vel_angle(self.pos, -2, self.angle),
            self.angle, [0, 5, 10, 0, {"Duration": 12,  "Growth": 4, "Damage mod": 1}])
        Bullets.spawn_bullet(
            self, entities, Bullets.Melee, self.pos,
            self.angle, [0, 180, 32, 15, {"Damage type": "Physical"}])

        self.free_var["Next attack"] = "Grenade"

        Fun.play_sound("Skill 2", "SFX")
    else:
        entities["particles"].append(Particles.LineParticle(self.pos, Fun.RED, 1, self.free_var['Startup lag'],
                                                      self.angle, width=3))
    #


def wheel_grenades(self, entities, level):
    if start_up_lag_handler(self, 120):
        for x in range(8):
            Bullets.spawn_bullet(
                self, entities, Bullets.GrenadeType2, [self.pos[0], self.pos[1]],
                                 self.aim_angle + random.randint(-33, 33),
                [[3, 3, 4, 4, 4, 6, 6, 8][x], 100, 4, 20,
                 {"Incendiary": {
                     "Amount of Bullets": 18, "Speed": 2.4, "Duration": 160, "Radius": 8, "Damage": 18,
                     "Fire property": {
                         "Particle allowed": True, "Burn chance": 1, "Burn duration": 30, "Colour": Fun.RED}
                 }}])
        # self.no_shoot_state = 320
        Fun.play_sound("Attack big", "SFX")
        self.free_var["Next attack"] = "Slide"
    elif self.free_var['Startup lag'] == 1:
        entities["particles"].append(Particles.GrowingCircle(self.pos, Fun.RED,
                                                       2.5333333333333333333333333333333 / 2, 120, 1, 5))
    #



def crab_charge_attack(self, entities, level):
    self.no_shoot_state = 240
    self.vel = Fun.move_with_vel_angle(self.vel, 25, Fun.angle_between(self.target.pos, self.pos))


def crab_spit_attack(self, entities, level):
    self.free_var["Spit length"], self.free_var["Spit duration"] = 1, 50


def crab_pincer_attack(self, entities, level, side="Right"):
    animation_mod = {"Right": 1,
                     "Left": -1}[side]
    if start_up_lag_handler(self, 120):
        # Resets the position
        self.free_var[f"{side} Pincer"] = {
            "Right": [
                [[12, -60], 0, 0, 15, 5, (255, 175, 100)],
                [[], 0, 0, 10, 5, Fun.AMBER]
            ],
            "Left": [
                [[12, 60], 0, 0, 15, 5, (255, 175, 100)],
                [[], 0, 0, 10, 5, Fun.AMBER]
            ]}[side]
        # Does the attack
        player = self.target
        end_of_leg = [0, 0]
        previous_leg = 0
        for leg in self.free_var[f"{side} Pincer"]:
            if leg[0]:
                # Calculates the first joint of the leg
                temp_pos = Fun.move_with_vel_angle(self.pos, leg[0][0], self.angle + leg[0][1])
                # Get the end of that bone
                end_of_leg = Fun.move_with_vel_angle(temp_pos, leg[3], leg[0][1] + leg[1] + self.angle)
            else:
                start_of_leg = end_of_leg
                # Find the angle to use
                leg_angle = self.free_var[f"{side} Pincer"][previous_leg][1] + leg[1] + self.angle
                end_of_leg = Fun.move_with_vel_angle(start_of_leg, leg[3], leg_angle)
                previous_leg += 1

        pos = end_of_leg

        # Shoots the bullets
        for x in range(3):
            Bullets.spawn_bullet(self, entities, Bullets.Bullet, [pos[0], pos[1]],
                                 Fun.angle_between(player.pos, pos) - 15 + 15 * x,
                                 [4, 200, 8, 25, {"Piercing": True, "Smoke": False}])

        entities["particles"].append(Particles.GrowingCircle(pos, Fun.WHITE, 4, 16, 2, 8))
        Fun.play_sound("Rifle", "SFX")
        self.free_var["Next pincer"] = {"Right": "Left",
                                        "Left": "Right"}[side]

    elif self.free_var["Startup lag"] == 1:
        self.free_var[f"{side} Pincer"][0][2] = -1 * animation_mod
        self.free_var[f"{side} Pincer"][1][2] = -1 * animation_mod
    elif self.free_var["Startup lag"] == 90:
        self.free_var[f"{side} Pincer"][0][2] = 3 * animation_mod
        self.free_var[f"{side} Pincer"][1][2] = 3 * animation_mod
    #


def crab_pincer_attack_right(self, entities, level):
    crab_pincer_attack(self, entities, level, side="Right")


def crab_pincer_attack_left(self, entities, level):
    crab_pincer_attack(self, entities, level, side="Left")

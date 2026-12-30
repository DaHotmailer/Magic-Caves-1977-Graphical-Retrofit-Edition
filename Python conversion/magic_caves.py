#!/usr/bin/env python3
"""
MAGIC CAVES (1977) - Original by John B. Trenholme (licensed via Sam Trenholme)
Converted from Business BASIC (1977) to Python 3 for modern systems.
Original Game & Concept : Copyright © 1977 John B. Trenholme (Business BASIC)
Conversion: Jeroen van Dinther (DaHotmailer)

SPDX-License-Identifier: GPL-2.0-or-later

This program is free software; you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation; either version 2 of the License, or
(at your option) any later version.

Use:
    python magic_caves.py
"""

import os
import random
import sys
import time

TREASURE_KEYS = ["C", "E", "J", "N", "O", "P", "V", "Z"]
TREASURE_NAMES = [
    "Crown", "Emerald", "Jewelry", "Nugget",
    "Opal", "Pearl", "Vase", "Zircon",
]
TREASURE_DESCS = [
    "A jewel-studded Crown is on the ground.",
    "An Emerald the size of an egg is here.",
    "Precious Jewelry is scattered about.",
    "A Nugget of pure gold lies nearby.",
    "A shimmering Opal reflects the light.",
    "A fabulous Pearl is off to one side.",
    "In one corner is a valuable Chinese Vase.",
    "A gigantic Zircon glitters by your feet.",
]

WEAPON_KEYS = ["A", "B", "F", "K", "R", "S", "T", "W"]
WEAPON_NAMES = [
    "Axe", "Bird", "Flint", "Knife",
    "Ring", "Sword", "Toad", "Wand",
]
WEAPON_DESCS = [
    "The rough-hewn bronze Axe of a dwarf",
    "A happy, singing little yellow bird",
    "A piece of hard, grey Flint",
    "A curved Knife with a carved handle",
    "An old iron Ring with peculiar markings",
    "An ancient rusty Sword with no scabbard",
    "A very small, frightened cave Toad",
    "A long blue magician's Wand with a star at the end",
]
WEAPON_ATTACKS = [
    "You swing the bronze axe at",
    "The little bird darts forward and pecks",
    "The flint hits a rock; sparks fly onto",
    "You thrust your knife toward",
    "Blue light springs from the ring onto",
    "You swing your sword straight at",
    "The toad's long tongue darts out to hit",
    "Red smoke flows from the wand and surrounds",
]

DANGERS = [
    ("bat", "A giant bat with poison fangs swoops toward you!"),
    ("bear", "A ferocious cave bear tries to crush you!"),
    ("dragon", "A huge green dragon breathes fire toward you!"),
    ("dwarf", "A threatening dwarf chops at you with his axe!"),
    ("ogre", "The ogre who lives in these caves hurls a boulder!"),
    ("pirate", "A bearded pirate swings his cutlass at your head!"),
    ("snake", "A big black snake tries to wrap you in its coils!"),
    ("spider", "A monstrous spider spins a sticky web toward you!"),
]

CAVE_DESCRIPTIONS = {
    1: "This is the entrance pit.  Above is daylight, but\nin all other directions it is dark.",
    2: "You are lost in a maze of twisting tunnels.",
    3: "Swaying tendrils of white mist obscure the\nview in all directions.",
    4: "A splashing stream cascades over a waterfall\non the side of the room.",
    5: "Boulders fill the cave on all sides.",
    6: "A rumbling volcano pours forth lava, filling the\narea with heat and smoke.",
    7: "The path is on the edge of a deep chasm.",
    8: "The walls are studded with fossil shells.",
    9: "A cold, icy wind is howling through.",
    10: "Gnawed bones are scattered about.  This is\nthe home of a cave ogre.",
    11: "White sand covers most of the floor.",
    12: "Bubbling mud pots fill the air with the\npungent smell of sulfur.",
    13: "Moss covers the floor and walls.",
    14: "Glistening ice covers one wall,\nand chills the air.",
    15: "This is almost too narrow to get through.",
    16: "You must crawl under a low roof over cobbled stones.",
    17: "The walls are majestic pillars of orange stone.",
    18: "A vast cavern extends into the gloom.",
    19: "Sharp fragments of stone lie all about.",
    20: "You have to squeeze through narrow cracks\nin the solid rock.",
    21: "There is a deep fissure in the center.",
    22: "Lacy curtains of stalactites hang down\nfrom the ceiling on all sides.",
    23: "A rockfall has filled most of the area.",
    24: "A quiet pond of clear water is on the side.",
    25: "There are crude furnishings made of old ship's\ntimbers.  This is the den of a pirate.",
    26: "Holes of all sizes cover the walls.",
    27: "Slippery mud makes the footing treacherous.",
    28: "A small stream meanders along the side.",
    29: "This is a low, sloping hallway.",
    30: "Peculiar footprints disturb the dust.",
    31: "There are rustling and squeaking noises from\nthe darkness above you.",
    32: "Everything is covered by a thick dust layer.",
    33: "This is a high, echoing chamber.",
    34: "A huge spider web is strung overhead.",
    35: "Dwarves have been digging for treasure.",
    36: "Flashing sheets of pure alabaster form the\nwalls, and white gravel crunches underfoot.",
    37: "Several columns join to form a dome.",
    38: "There are scorched marks on all the walls.\nThis appears to be the home of a dragon.",
    39: "This is a high, echoing chamber.",
}


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def ask_float(prompt):
    while True:
        try:
            val = input(prompt).strip()
            return float(val)
        except ValueError:
            print("Please enter a valid number.")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            sys.exit(0)


def parse_command(raw):
    q = raw.strip().upper()
    if not q:
        return "", "", ""
    parts = q.split()
    a = parts[0][0]
    b = parts[1][0] if len(parts) > 1 else ""
    return q, a, b


class MagicCavesGame:
    def __init__(self, delay_sec=0.8):
        self.delay_sec = delay_sec
        self.rng = random.Random()
        self.X0 = 5
        self.Y0 = 5
        self.Z0 = 5
        self.X1 = self.X0 - 1
        self.Y1 = self.Y0 - 1
        self.Z1 = self.Z0 - 1
        self.T0 = 8
        self.D0 = 8

    def fna(self, t):
        return int(t * self.rng.random())

    def print_intro(self):
        clear_screen()
        print(" " * 15 + "*** THIS IS THE MAGIC CAVES GAME ***\n")
        print("  While wandering through a deep forest, you come upon an old")
        print("man, who tells you of a nearby series of caverns with fabulous")
        print('treasures, but also fearsome dangers.  "Many have entered to get')
        print('rich," he says, "but few have returned."  You decide to go in.  He')
        print('tells you as you set off, "They say that magic works down there."')
        print()
        print("  I will act as eyes, hands and feet for you.  Just tell me")
        print("what to do, and I will obey.  However, I am not very smart, so")
        print("only tell me one or two words at a time; I really only read the")
        print("first letter of each word.  The action words I know are:")
        print(f"{'Drop (thing)':<16}{'Help':<16}{'Move (way)':<16}Use (thing)")
        print(f"{'Get (thing)':<16}{'Inventory':<16}{'Quit':<13}(e)Xamine caves")
        print("  For example, to move downward, say Move Down or M D (not MD).")
        print("You can acquire or give up things with get and drop.  You use a")
        print("thing to defend yourself.  Don't G, M, OR U dangerous critters.\n")

    def setup(self, start_num, diff_input):
        j = abs(start_num)
        if j > 1:
            j = 1.0 / j
        if j == 0 or j == 1:
            j = 1.0 / 7.0
        self.rng.seed(j)
        self.difficulty_raw = diff_input
        self.D = 0.008 * diff_input + 0.1

        print("\nExcuse me... ", end="", flush=True)
        self.C0 = 35 + self.fna(self.Z0)
        self.C1 = self.C0 - 1
        self.S = 0
        self.M = 0

        self.F = [0] * self.T0
        self.grid = [
            [[self.fna(3) - 3 for _ in range(self.Z0)] for _ in range(self.Y0)]
            for _ in range(self.X0)
        ]

        A = [0] * self.C0
        A[0] = 1
        A[1] = 3
        for idx in range(2, self.C1):
            A[idx] = idx + 2
            k = self.fna(idx) + 1
            if k < idx:
                A[idx], A[k] = A[k], A[idx]
        A[self.C1] = 2

        x = self.fna(self.X0)
        y = self.fna(self.Y0)
        self.X4 = x
        self.Y4 = y

        print("while I do... ", end="", flush=True)
        z = self.Z1
        z2 = -1
        n = 0
        k = max(1, int(self.C0 / self.Z0) - 1)

        while n <= self.C1:
            if z2 < 0:
                self.grid[x][y][z] = A[n]
                n += 1
                if n > self.C1:
                    break
            else:
                while True:
                    x = self.fna(self.X0)
                    y = self.fna(self.Y0)
                    if self.grid[x][y][z] >= 0:
                        break

            for _ in range(k):
                while True:
                    x2 = self.fna(2)
                    y2 = 1 - x2
                    t = 2 * self.fna(2) - 1
                    x2 *= t
                    y2 *= t
                    nx, ny = x + x2, y + y2
                    if nx < 0 or nx > self.X1 or ny < 0 or ny > self.Y1:
                        continue
                    x, y = nx, ny
                    if self.grid[x][y][z] > 0:
                        continue
                    break
                self.grid[x][y][z] = A[n]
                n += 1
                if n > self.C1:
                    break

            z += z2
            if z < 0:
                z = 0
                z2 = 1
                k = 1

        self.T = [self.fna(self.C0 - 2) + 3 for _ in range(self.T0)]
        print("a little digging!")
        print(f"Start at X= {self.X4}  Y= {self.Y4}  Z= {self.Z1}\n")

        self.R = [A[self.fna(0.7 * self.C1) + 1] for _ in range(self.D0)]

        c2 = int(0.07 * self.C0) + 1
        c3 = self.C1 - 1 - self.fna(c2)
        self.D_loc = [0] * self.D0
        for idx in range(self.D0):
            self.D_loc[idx] = A[c3]
            c3 -= c2

        self.E = [0] * self.D0
        for idx in range(1, self.D0):
            self.E[idx] = idx
            k = self.fna(idx + 1)
            self.E[idx], self.E[k] = self.E[k], self.E[idx]

        self.M_word = "".join(chr(65 + self.fna(26)) for _ in range(3 + self.fna(5)))
        self.N_word = "".join(chr(65 + self.fna(26)) for _ in range(3 + self.fna(5)))

        # Bug fix relative to the 1977 original (line 0850 set Z6 instead of Z5)
        while True:
            self.X5 = self.fna(self.X0)
            self.Y5 = self.fna(self.Y0)
            self.Z5 = self.fna(self.Z1)
            self.M1 = self.grid[self.X5][self.Y5][self.Z5]
            if self.M1 >= 0:
                break

        while True:
            self.X6 = self.fna(self.X0)
            self.Y6 = self.fna(self.Y0)
            self.Z6 = self.fna(self.Z1)
            self.M2 = self.grid[self.X6][self.Y6][self.Z6]
            if self.M2 >= 0:
                break

        self.H = -1
        self.D_name = ""
        self.X8 = 1
        self.X = self.X4
        self.Y = self.Y4
        self.Z = self.Z1
        self.C = 1
        self.L = 1

    def calc_score(self):
        return self.S + sum(100 for loc in self.T if loc == 1)

    def validate_object(self, b, include_treasures):
        if include_treasures:
            if b in TREASURE_KEYS or b == "L" or b in WEAPON_KEYS:
                return True
            print("I don't understand.  The things I can handle are:")
            print("Crown Emerald Jewelry Lamp Nugget")
            print("Opal Pearl Vase Zircon")
            print("Axe Bird Flint Knife")
            print("Ring Sword Toad Wand")
            return False
        else:
            if b in WEAPON_KEYS:
                return True
            print("What?  You can use these to defend yourself:")
            print("Axe Bird Flint Knife")
            print("Ring Sword Toad Wand")
            return False

    def describe_cave(self):
        if abs(self.L) != self.C and self.C != 1:
            print("### It is pitch dark.  If you go on, you may fall into a pit!")
            return False

        if self.C != 2:
            print(f"*** You are in cave {self.C}")
        else:
            print("*** ", end="")

        print(CAVE_DESCRIPTIONS.get(self.C, "This is a high, echoing chamber."))

        for idx in range(self.T0):
            if self.T[idx] == self.C:
                print(TREASURE_DESCS[idx])

        for idx in range(self.D0):
            if self.R[idx] == self.C:
                print(f"{WEAPON_DESCS[idx]} is here.")

        if self.M1 == self.C:
            print(f"'Magic word {self.M_word}' is carved on the wall here.")
        if self.M2 == self.C:
            print(f"'{self.N_word}' is scrawled in the dust on the floor.")
        if self.L == self.C:
            print("A flickering oil Lamp burns dimly.")

        if self.X8 == 1:
            self.X8 = 0
            return False
        return True

    def check_danger(self):
        self.H = -1
        for idx in range(self.D0):
            if self.D_loc[idx] == self.C:
                self.H = idx
        if self.H == -1:
            return "continue"

        self.D_name, msg = DANGERS[self.H]
        print(msg)
        if self.delay_sec > 0:
            time.sleep(self.delay_sec)
        if self.rng.random() <= 0.1 * self.D:
            print(f"AAARRRRRGGGHHHHHHH!!!!  The {self.D_name} got you!")
            return self.handle_death()
        if self.rng.random() <= 0.5:
            print(f"That was close!  The {self.D_name} almost got you!")
        return "continue"

    def handle_death(self):
        print("\nUnfortunately, you are now dead.")
        self.S -= 300
        print(f"As a result, your score is {self.S}.\n")
        print("I can reincarnate you, but it will cost 100 points.")
        ans = input("Shall I do it? ").strip().upper()
        if not ans.startswith("Y"):
            return "gameover"
        self.return_to_entrance(cost=100)
        return "described"

    def return_to_entrance(self, cost=100):
        self.S -= cost
        self.T = [abs(v) for v in self.T]
        self.R = [abs(v) for v in self.R]
        self.move_to_cave(1, self.X4, self.Y4, self.Z1)

    def move_to_cave(self, c9, x3, y3, z3):
        for idx in range(self.T0):
            if self.T[idx] < 0:
                self.T[idx] = -c9
        for idx in range(self.D0):
            if self.R[idx] < 0:
                self.R[idx] = -c9
        if self.L < 0:
            self.L = -c9

        occupied = any(loc == c9 for loc in self.D_loc)
        if not (self.rng.random() > self.D or c9 == 1 or c9 == 2 or occupied):
            for idx in range(self.D0):
                if self.D_loc[idx] == self.C:
                    self.D_loc[idx] = c9

        self.C = c9
        for idx in range(self.T0):
            if self.T[idx] == self.C and self.F[idx] == 0 and self.L == -self.C:
                self.F[idx] = 1
                self.S += 50

        self.X, self.Y, self.Z = x3, y3, z3

    def show_map(self):
        while True:
            raw = input("Z? ").strip()
            try:
                z7 = int(raw)
            except ValueError:
                return
            if z7 < 0 or z7 > self.Z1:
                return
            for y7 in range(self.Y1, -1, -1):
                row = " " * 10 + "".join(f"{self.grid[x7][y7][z7]:<6}" for x7 in range(self.X0))
                print(row)

    def end_game(self):
        s9 = self.calc_score()
        diff_display = round((self.D - 0.1) / 0.008)
        print("\nYour adventures in the caves are over.")
        print(f"Your final score is {s9}... at difficulty level {diff_display}.\n")
        if s9 < 0:
            print("Better luck next time!")
        elif s9 < 1000:
            print("You need more practice.")
        elif s9 < 2000:
            print("You did pretty well!")
        elif s9 < 2500:
            print("You're really very good!!")
        elif s9 < 2800:
            print("You did a fantastic job!!!")
        else:
            print("That's the highest possible score!!!!")
        print("\nThanks for playing the game.")

    def run(self):
        self.print_intro()
        start_num = ask_float("  Start Number (Different numbers give different games): ")
        while True:
            diff_input = ask_float("  Level of difficulty (0=Easy, 100=hard): ")
            if 0 <= diff_input <= 100:
                break
        self.setup(start_num, diff_input)

        state = "describe"
        while True:
            if state == "describe":
                should_check = self.describe_cave()
                state = "danger" if should_check else "prompt"
                continue

            if state == "danger":
                res = self.check_danger()
                if res == "gameover":
                    self.end_game()
                    return
                elif res == "described":
                    state = "describe"
                else:
                    state = "prompt"
                continue

            # state == "prompt"
            s9 = self.calc_score()
            if s9 == 2800:
                self.end_game()
                return

            self.M += 1
            try:
                raw = input(f"Move {self.M} - Score {s9} - Your command? ")
            except (EOFError, KeyboardInterrupt):
                print()
                self.end_game()
                return

            q, a, b = parse_command(raw)

            # Magic words
            if q == self.M_word and self.C == self.M1:
                self.move_to_cave(1, self.X4, self.Y4, self.Z1)
                state = "describe"
                continue
            if q == self.M_word and self.C == 1:
                self.move_to_cave(self.M1, self.X5, self.Y5, self.Z5)
                state = "describe"
                continue
            if q == self.N_word and self.C == self.M2:
                self.move_to_cave(1, self.X4, self.Y4, self.Z1)
                state = "describe"
                continue
            if q == self.N_word and self.C == 1:
                self.move_to_cave(self.M2, self.X6, self.Y6, self.Z6)
                state = "describe"
                continue

            if a == "D":
                if not b:
                    print("Drop what object?")
                elif self.validate_object(b, include_treasures=True):
                    if b in TREASURE_KEYS:
                        idx = TREASURE_KEYS.index(b)
                        if self.T[idx] == -self.C:
                            self.T[idx] = self.C
                            print("Ok")
                        else:
                            print("You're not carrying it.")
                    elif b in WEAPON_KEYS:
                        idx = WEAPON_KEYS.index(b)
                        if self.R[idx] == -self.C:
                            self.R[idx] = self.C
                            print("Ok")
                        else:
                            print("You're not carrying it.")
                    elif b == "L":
                        if self.L == -self.C:
                            self.L = self.C
                            print("Ok")
                        else:
                            print("You're not carrying it.")

            elif a == "G":
                if not b:
                    print("Get what object?")
                elif self.validate_object(b, include_treasures=True):
                    carried = (
                        sum(1 for v in self.T if v < 0)
                        + sum(1 for v in self.R if v < 0)
                        + (1 if self.L < 0 else 0)
                    )
                    if carried >= 8:
                        print("You're carrying too much!  Drop something first.")
                    elif b in TREASURE_KEYS:
                        idx = TREASURE_KEYS.index(b)
                        if self.T[idx] == self.C:
                            self.T[idx] = -self.C
                            print("Ok")
                        elif self.T[idx] == -self.C:
                            print("You're already carrying it.")
                        else:
                            print("I can't find that anywhere in this cave.")
                    elif b in WEAPON_KEYS:
                        idx = WEAPON_KEYS.index(b)
                        if self.R[idx] == self.C:
                            self.R[idx] = -self.C
                            print("Ok")
                        elif self.R[idx] == -self.C:
                            print("You're already carrying it.")
                        else:
                            print("I can't find that anywhere in this cave.")
                    elif b == "L":
                        if self.L == self.C:
                            self.L = -self.C
                            print("Ok")
                        elif self.L == -self.C:
                            print("You're already carrying it.")
                        else:
                            print("I can't find that anywhere in this cave.")

            elif a == "H":
                print("A tall wizard with piercing eyes appears in a puff")
                print('of green smoke.  He says, "I can whisk you out of')
                print('here, but it will cost you 100 points."')
                ans = input("Do you want to go? ").strip().upper()
                if ans.startswith("Y"):
                    self.return_to_entrance(cost=100)
                    state = "describe"
                else:
                    state = "danger"

            elif a == "I":
                items = []
                for idx in range(self.T0):
                    if self.T[idx] < 0:
                        items.append(TREASURE_NAMES[idx])
                for idx in range(self.D0):
                    if self.R[idx] < 0:
                        items.append(WEAPON_NAMES[idx])
                if self.L < 0:
                    items.append("Lamp")
                if not items:
                    print("You're not carrying anything.")
                else:
                    print("You are now carrying:")
                    for item in items:
                        print(f"  {item}")

            elif a == "M":
                moves = {
                    "E": (1, 0, 0),
                    "W": (-1, 0, 0),
                    "N": (0, 1, 0),
                    "S": (0, -1, 0),
                    "U": (0, 0, 1),
                    "D": (0, 0, -1),
                }
                if b not in moves:
                    print("I can move you East, West, North, South, Up, and Down.")
                else:
                    x2, y2, z2 = moves[b]
                    if self.C == 1 and z2 == 1:
                        print("This isn't a forest game.")
                    else:
                        x3, y3, z3 = self.X + x2, self.Y + y2, self.Z + z2
                        c9 = -3 + self.fna(3)
                        if 0 <= x3 <= self.X1 and 0 <= y3 <= self.Y1 and 0 <= z3 <= self.Z1:
                            c9 = self.grid[x3][y3][z3]
                        if c9 > 0:
                            self.move_to_cave(c9, x3, y3, z3)
                            state = "describe"
                        else:
                            print("In that direction there is ", end="")
                            if c9 == -1:
                                print("a passage too narrow to follow.")
                                state = "danger"
                            elif c9 == -2:
                                print("only solid rock.")
                                state = "danger"
                            else:
                                if abs(self.L) == self.C:
                                    print("a deep, dangerous pit.")
                                    state = "danger"
                                else:
                                    print("... YIIIEEEEEEE!!!")
                                    print("You stumbled into a pit in the dark!")
                                    res = self.handle_death()
                                    if res == "gameover":
                                        self.end_game()
                                        return
                                    state = "describe"

            elif a == "Q":
                ans = input("Do you really want to quit? ").strip().upper()
                if ans.startswith("Y"):
                    self.end_game()
                    return
                state = "describe"

            elif a == "U":
                if self.validate_object(b, include_treasures=False):
                    idx = WEAPON_KEYS.index(b)
                    if self.R[idx] == -self.C:
                        if self.H < 0:
                            print("There's no danger here.")
                        else:
                            print(f"{WEAPON_ATTACKS[idx]} the {self.D_name}!")
                            if self.delay_sec > 0:
                                time.sleep(self.delay_sec)
                            t = self.rng.random()
                            if self.E[idx] == self.H:
                                t = 1.0
                            if t >= self.D:
                                print(f"\nCongratulations!  You killed the {self.D_name}!\n")
                                self.D_loc[self.H] = 0
                                self.H = -1
                                self.S += 200
                            else:
                                print(f"There is no effect on the {self.D_name}!!!")
                                if self.rng.random() <= 0.1 * self.D:
                                    print(f"Oh, no!!!  The {self.D_name} has destroyed the {WEAPON_NAMES[idx].lower()}!")
                                    self.R[idx] = 0
                                state = "danger"
                    elif self.R[idx] == self.C:
                        print("You're not carrying it.")
                    else:
                        print("I can't find that anywhere in this cave.")

            elif a == "X":
                self.X8 = 1
                state = "describe"

            elif a == "Z":
                self.show_map()
                state = "describe"

            else:
                print("I am too stupid to understand your command.")
                print("Please say Drop, Get, Help, Inventory, Move,")
                print("Quit, Use or Xamine (sic) so I will comprehend.")


if __name__ == "__main__":
    game = MagicCavesGame()
    game.run()

# Defeat the Wizard: A Simple Text-Based RPG Game
# Allows players to choose a class and battle an Evil Wizard with unique abilities.

import random  # Adds unpredictability to attacks and heals
import sys  # Allows exiting the program


# ======================================
# CHARACTER CLASSES
# ======================================

# Base class for characters, handling attacks, heals, and stats
class Character:
    def __init__(self, name, health, attack_power):
        # Initialize character with name, health, and attack power
        self.name = name
        self.health = health
        self.max_health = health  # Caps healing
        self.attack_power = attack_power
        self.heal_uses = 3  # Limited heals
        self.stun_duration = 0  # Turns remaining stunned
        self.damage_reduction_next = 0.0  # For one-time damage reduction
        self.poison_blade_ticks = 0  # Poison ticks remaining

    def perform_attack(self, target):
        # Basic attack with 90% hit chance
        hit_chance = 0.9
        if random.random() < hit_chance:
            min_damage = self.attack_power - 5
            max_damage = self.attack_power + 10
            damage = random.randint(min_damage, max_damage)
            actual = target.take_damage(damage)  # use unified damage handling
            print(f"{self.name} attacks {target.name} for {actual} damage!")
            if target.health <= 0:
                print(f"{target.name} has been defeated!")
        else:
            print(f"{self.name} misses the attack on {target.name}!")

    def show_stats(self):
        # Display health, attack, and heal uses
        print(
            f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, "
            f"Attack Power: {self.attack_power}, Heal Uses: {self.heal_uses}"
        )
        if self.stun_duration > 0:
            print(f"  Stunned for {self.stun_duration} more turns.")
        if self.poison_blade_ticks > 0:
            print(f"  Poisoned for {self.poison_blade_ticks} more ticks.")

    def perform_heal(self):
        # Heal if uses remain, capped at max_health
        if self.heal_uses <= 0:
            print(f"{self.name} has no heals left!")
            return False
        min_heal = 20
        max_heal = 40
        heal_amount = random.randint(min_heal, max_heal)
        self.health = min(self.health + heal_amount, self.max_health)
        self.heal_uses -= 1
        print(
            f"{self.name} heals for {heal_amount} health! "
            f"Current health: {self.health}/{self.max_health}"
        )
        print(f"   Heal uses remaining: {self.heal_uses}")
        return True

    def _deal_damage(self, target, damage, ability_name):
        # Apply damage and check for defeat
        actual = target.take_damage(damage)  # use unified damage handling
        print(f"{self.name} uses {ability_name} on {target.name} for {actual} damage!")
        if target.health <= 0:
            print(f"{target.name} has been defeated!")

    def _try_attack(self, target, min_dmg, max_dmg, ability_name, hit_chance=0.9):
        # Attempt ability attack, return hit status
        if random.random() < hit_chance:
            damage = random.randint(min_dmg, max_dmg)
            self._deal_damage(target, damage, ability_name)
            return True
        else:
            print(f"{self.name} tries to use {ability_name} but misses!")
            return False

    def apply_stun(self, turns: int):
        # Interpret 'turns' as external offset; pass 2 to skip 1 turn, 3 to skip 2 turns
        effective = max(0, turns - 1)
        self.stun_duration = max(self.stun_duration, effective)

    # Unified incoming damage handler (supports one-time reductions, etc.)
    def take_damage(self, amount: int) -> int:
        # One-time 50% reduction for next hit (e.g., Warrior Defensive Stance)
        reduction = self.damage_reduction_next
        if reduction > 0:
            reduced_amount = max(0, int(round(amount * (1 - reduction))))
            # Reset the one-time reduction after applying
            self.damage_reduction_next = 0.0
            print(f"{self.name} reduces the incoming damage to {reduced_amount}!")
            self.health -= reduced_amount
            return reduced_amount
        # No reduction
        self.health -= amount
        return amount


# ======================================
# WARRIOR CLASS
# ======================================

class Warrior(Character):
    def __init__(self, name):
        # Initialize Warrior stats
        super().__init__(name, health=130, attack_power=26)
        self.shield_bash_uses = 2
        self.defensive_stance_uses = 2

    def perform_shield_bash(self, target):
        # High-damage attack, 90% hit chance; decrements on attempt
        if self.shield_bash_uses <= 0:
            print(f"{self.name} has no Shield Bash uses left!")
            return False
        hit = False
        if random.random() < 0.9:
            min_damage = 28
            max_damage = 52
            damage = random.randint(min_damage, max_damage)
            self._deal_damage(target, damage, "Shield Bash")
            hit = True
        else:
            print(f"{self.name} tries to use Shield Bash but misses!")
        self.shield_bash_uses -= 1
        print(f"   Shield Bash uses remaining: {self.shield_bash_uses}")
        return hit

    def perform_defensive_stance(self):
        # Reduces next incoming damage by 50%
        if self.defensive_stance_uses <= 0:
            print(f"{self.name} has no Defensive Stance uses left!")
            return False
        self.damage_reduction_next = 0.5
        print(f"{self.name} takes a defensive stance! Next attack will be reduced by 50%!")
        self.defensive_stance_uses -= 1
        print(f"   Defensive Stance uses remaining: {self.defensive_stance_uses}")
        return True

    def show_stats(self):
        # Show Warrior-specific stats
        super().show_stats()
        print(
            f"  Abilities remaining: "
            f"Shield Bash({self.shield_bash_uses}), "
            f"Defensive Stance({self.defensive_stance_uses})"
        )


# ======================================
# MAGE CLASS
# ======================================

class Mage(Character):
    def __init__(self, name):
        # Initialize Mage stats
        super().__init__(name, health=110, attack_power=26)
        self.fireball_uses = 2
        self.lightning_strike_uses = 2

    def cast_fireball(self, target):
        # Moderate damage spell, 90% hit chance; decrements on attempt
        if self.fireball_uses <= 0:
            print(f"{self.name} has no Fireball spells left!")
            return False
        hit = False
        if random.random() < 0.9:
            min_damage = 20
            max_damage = 42
            damage = random.randint(min_damage, max_damage)
            self._deal_damage(target, damage, "Fireball")
            hit = True
        else:
            print(f"{self.name} tries to use Fireball but misses!")
        self.fireball_uses -= 1
        print(f"   Fireball uses remaining: {self.fireball_uses}")
        return hit

    def cast_lightning_strike(self, target):
        # High-risk high-reward spell, 85% hit chance; decrements on attempt
        if self.lightning_strike_uses <= 0:
            print(f"{self.name} has no Lightning Strike spells left!")
            return False
        hit = False
        if random.random() < 0.85:
            min_damage = 22
            max_damage = 52
            damage = random.randint(min_damage, max_damage)
            self._deal_damage(target, damage, "Lightning Strike")
            hit = True
        else:
            print(f"{self.name} tries to use Lightning Strike but misses!")
        self.lightning_strike_uses -= 1
        print(f"   Lightning Strike uses remaining: {self.lightning_strike_uses}")
        return hit

    def show_stats(self):
        # Show Mage-specific stats
        super().show_stats()
        print(
            f"  Abilities remaining: "
            f"Fireball({self.fireball_uses}), "
            f"Lightning Strike({self.lightning_strike_uses})"
        )


# ======================================
# ARCHER CLASS
# ======================================

class Archer(Character):
    def __init__(self, name):
        # Initialize Archer stats
        super().__init__(name, health=105, attack_power=24)
        self.multi_shot_uses = 1
        self.explosive_shot_uses = 1
        self.stun_shot_uses = 1

    def perform_multi_shot(self, target):
        # Guaranteed hit damage
        if self.multi_shot_uses <= 0:
            print(f"{self.name} has no Multi Shot arrows left!")
            return False
        min_damage = 28
        max_damage = 52
        damage = random.randint(min_damage, max_damage)
        self._deal_damage(target, damage, "Multi Shot")
        self.multi_shot_uses -= 1
        print(f"   Multi Shot uses remaining: {self.multi_shot_uses}")
        return True

    def perform_explosive_shot(self, target):
        # High damage, 90% hit chance; decrements on attempt
        if self.explosive_shot_uses <= 0:
            print(f"{self.name} has no Explosive Shot arrows left!")
            return False
        hit = False
        if random.random() < 0.9:
            min_damage = 30
            max_damage = 60
            damage = random.randint(min_damage, max_damage)
            self._deal_damage(target, damage, "Explosive Shot")
            hit = True
        else:
            print(f"{self.name} tries to use Explosive Shot but misses!")
        self.explosive_shot_uses -= 1
        print(f"   Explosive Shot uses remaining: {self.explosive_shot_uses}")
        return hit

    def perform_stun_shot(self, target):
        # Damage and stun, 90% hit chance; decrements on attempt
        if self.stun_shot_uses <= 0:
            print(f"{self.name} has no Stun Shot arrows left!")
            return False
        hit = False
        if random.random() < 0.9:
            min_damage = 30
            max_damage = 60
            damage = random.randint(min_damage, max_damage)
            self._deal_damage(target, damage, "Stun Shot")
            target.apply_stun(2)  # Pass 2 -> effective 1-turn stun
            print(f"{self.name} stuns {target.name} with Stun Shot!")
            hit = True
        else:
            print(f"{self.name} tries to use Stun Shot but misses!")
        self.stun_shot_uses -= 1
        print(f"   Stun Shot uses remaining: {self.stun_shot_uses}")
        return hit

    def show_stats(self):
        # Show Archer-specific stats
        super().show_stats()
        print(
            f"  Abilities remaining: "
            f"Multi Shot({self.multi_shot_uses}), "
            f"Explosive Shot({self.explosive_shot_uses}), "
            f"Stun Shot({self.stun_shot_uses})"
        )


# ======================================
# KNIGHT/PALADIN CLASS
# ======================================

class Knight(Character):
    def __init__(self, name):
        # Initialize Knight stats
        super().__init__(name, health=115, attack_power=25)
        self.divine_strike_uses = 2
        self.blessing_of_healing_uses = 2

    def perform_divine_strike(self, target):
        # Holy damage, 90% hit chance; decrements on attempt
        if self.divine_strike_uses <= 0:
            print(f"{self.name} has no Divine Strike uses left!")
            return False
        hit = False
        if random.random() < 0.9:
            min_damage = 28
            max_damage = 55
            damage = random.randint(min_damage, max_damage)
            self._deal_damage(target, damage, "Divine Strike")
            hit = True
        else:
            print(f"{self.name} tries to use Divine Strike but misses!")
        self.divine_strike_uses -= 1
        print(f"   Divine Strike uses remaining: {self.divine_strike_uses}")
        return hit

    def perform_blessing_of_healing(self):
        # Strong self-heal
        if self.blessing_of_healing_uses <= 0:
            print(f"{self.name} has no Blessing of Healing uses left!")
            return False
        min_heal = 30
        max_heal = 55
        heal = random.randint(min_heal, max_heal)
        self.health = min(self.max_health, self.health + heal)
        print(f"{self.name} uses Blessing of Healing and restores {heal} health!")
        self.blessing_of_healing_uses -= 1
        print(f"   Blessing of Healing uses remaining: {self.blessing_of_healing_uses}")
        return True

    def show_stats(self):
        # Show Knight-specific stats
        super().show_stats()
        print(
            f"  Abilities remaining: "
            f"Divine Strike({self.divine_strike_uses}), "
            f"Blessing of Healing({self.blessing_of_healing_uses})"
        )


# ======================================
# ASSASSIN CLASS
# ======================================

class Assassin(Character):
    def __init__(self, name):
        # Initialize Assassin stats
        super().__init__(name, health=100, attack_power=26)
        self.backstab_uses = 2
        self.poisoned_blade_uses = 1
        self.smoke_bomb_uses = 1

    def perform_backstab(self, target):
        # Guaranteed hit for 42-55 damage
        if self.backstab_uses <= 0:
            print(f"{self.name} has no Backstab uses left!")
            return False
        min_damage = 42
        max_damage = 55
        damage = random.randint(min_damage, max_damage)
        self._deal_damage(target, damage, "Backstab")
        self.backstab_uses -= 1
        print(f"   Backstab uses remaining: {self.backstab_uses}")
        return True

    def perform_poisoned_blade(self, target):
        # Guaranteed hit for 30-40, then apply 3 poison ticks (10-15) on wizard turns
        if self.poisoned_blade_uses <= 0:
            print(f"{self.name} has no Poisoned Blade uses left!")
            return False
        min_damage = 30
        max_damage = 40
        damage = random.randint(min_damage, max_damage)
        self._deal_damage(target, damage, "Poisoned Blade")
        target.poison_blade_ticks += 3
        print("   The poison will linger for 3 turns.")
        self.poisoned_blade_uses -= 1
        print(f"   Poisoned Blade uses remaining: {self.poisoned_blade_uses}")
        return True

    def perform_smoke_bomb(self, target):
        # Stun wizard for 1 turn
        if self.smoke_bomb_uses <= 0:
            print(f"{self.name} has no Smoke Bombs left!")
            return False
        target.apply_stun(2)  # Pass 2 -> effective 1-turn stun
        print(f"{self.name} throws a Smoke Bomb! {target.name} is stunned!")
        self.smoke_bomb_uses -= 1
        print(f"   Smoke Bomb uses remaining: {self.smoke_bomb_uses}")
        return True

    def show_stats(self):
        # Show Assassin-specific stats
        super().show_stats()
        print(
            f"  Abilities remaining: "
            f"Backstab({self.backstab_uses}), "
            f"Poisoned Blade({self.poisoned_blade_uses}), "
            f"Smoke Bomb({self.smoke_bomb_uses})"
        )

# ======================================
# SHAMAN CLASS
# ======================================

# Shaman: Control, summons, and strong heals
class Shaman(Character):
    def __init__(self, name):
        # Initialize Shaman stats
        super().__init__(name, health=110, attack_power=23)
        self.roots_uses = 1
        self.summon_uses = 2
        self.healing_rain_uses = 1

    def cast_entangling_roots(self, target):
        # Stun wizard for 2 turns
        if self.roots_uses <= 0:
            print(f"{self.name} has no Entangling Roots left!")
            return False
        target.apply_stun(3)  # Pass 3 -> effective 2-turn stun
        print(f"{self.name} casts Entangling Roots! {target.name} is stunned for 2 turns.")
        self.roots_uses -= 1
        print(f"   Entangling Roots uses remaining: {self.roots_uses}")
        return True

    def cast_summon_spirit(self, target):
        # Summon a hawk (25), wolf (35), or bear (60) for immediate strike
        if self.summon_uses <= 0:
            print(f"{self.name} has no Summons left!")
            return False
        spirit, damage = random.choice([("Hawk", 25), ("Wolf", 35), ("Bear", 60)])
        self._deal_damage(target, damage, f"{spirit} Spirit")
        self.summon_uses -= 1
        print(f"   Summon uses remaining: {self.summon_uses}")
        return True

    def cast_healing_rain(self):
        # Strong self-heal: 40-60
        if self.healing_rain_uses <= 0:
            print(f"{self.name} has no Healing Rain left!")
            return False
        heal = random.randint(40, 60)
        self.health = min(self.max_health, self.health + heal)
        print(f"{self.name} casts Healing Rain and restores {heal} health!")
        self.healing_rain_uses -= 1
        print(f"   Healing Rain uses remaining: {self.healing_rain_uses}")
        return True

    def show_stats(self):
        # Show Shaman-specific stats
        super().show_stats()
        print(
            f"  Abilities remaining: "
            f"Entangling Roots({self.roots_uses}), "
            f"Summon Spirit({self.summon_uses}), "
            f"Healing Rain({self.healing_rain_uses})"
        )


# ======================================
# EVIL WIZARD CLASS
# ======================================

# Evil Wizard: Boss with dark magic
class EvilWizard(Character):
    def __init__(self, name):
        # Initialize Wizard stats
        super().__init__(name, health=125, attack_power=22)
        self.dark_magic_uses = 2
        self.shadow_bolt_uses = 1
        self.time_warp_uses = 1
        self.curse_uses = 2
        self.is_channeling = False
        self.channeling_turns = 0
        # Removed duplicate poison tick tracking; base class already defines it

    def perform_regenerate(self):
        # Wizard heal mechanic
        if self.heal_uses <= 0:
            print(f"{self.name} has no regenerates left!")
            return False
        min_heal = 18
        max_heal = 45
        heal_amount = random.randint(min_heal, max_heal)
        self.health = min(self.health + heal_amount, self.max_health)
        self.heal_uses -= 1
        print(f"{self.name} regenerates {heal_amount} health! Current health: {self.health}/{self.max_health}")
        print(f"   Regenerate uses remaining: {self.heal_uses}")
        return True

    def cast_dark_magic(self, target):
        # Guaranteed high damage
        if self.dark_magic_uses <= 0:
            print(f"{self.name} has no Dark Magic left!")
            return False
        min_damage = 25
        max_damage = 45
        damage = random.randint(min_damage, max_damage)
        self._deal_damage(target, damage, "Dark Magic")
        self.dark_magic_uses -= 1
        print(f"   Dark Magic uses remaining: {self.dark_magic_uses}")
        return True

    def cast_shadow_bolt(self, target):
        # High damage with channeling heal
        if self.shadow_bolt_uses <= 0:
            print(f"{self.name} has no Shadow Bolt left!")
            return False
        min_damage = 30
        max_damage = 60
        damage = random.randint(min_damage, max_damage)
        self._deal_damage(target, damage, "Shadow Bolt")
        self.shadow_bolt_uses -= 1
        self.is_channeling = True
        self.channeling_turns = 1
        print(f"   Shadow Bolt uses remaining: {self.shadow_bolt_uses}")
        return True

    def perform_time_warp(self, target):
        # Damage and stun player
        if self.time_warp_uses <= 0:
            print(f"{self.name} has no Time Warp left!")
            return False
        min_damage = 20
        max_damage = 45
        damage = random.randint(min_damage, max_damage)
        actual = target.take_damage(damage)
        target.apply_stun(2)  # Pass 2 -> effective 1-turn stun
        print(f"{self.name} uses Time Warp on {target.name} for {actual} damage and stuns them!")
        self.time_warp_uses -= 1
        print(f"   Time Warp uses remaining: {self.time_warp_uses}")
        return True

    def perform_curse(self, target):
        # Low damage, no miss
        if self.curse_uses <= 0:
            print(f"{self.name} has no Curse left!")
            return False
        min_damage = 15
        max_damage = 25
        damage = random.randint(min_damage, max_damage)
        actual = target.take_damage(damage)
        print(f"{self.name} curses {target.name} for {actual} damage!")
        self.curse_uses -= 1
        print(f"   Curse uses remaining: {self.curse_uses}")
        return True

    def show_stats(self):
        # Show Wizard-specific stats with base status lines (stun/poison)
        super().show_stats()
        print(
            f"  Abilities remaining: "
            f"Dark Magic({self.dark_magic_uses}), "
            f"Shadow Bolt({self.shadow_bolt_uses}), "
            f"Time Warp({self.time_warp_uses}), "
            f"Curse({self.curse_uses})"
        )


# ======================================
# VICTORY CHECK
# PLAYER & WIZARD TURN HANDLERS
# ======================================

# Victory check and turn handlers
def check_victory_condition(player, wizard):
    # Check for win/loss
    if wizard.health <= 0:
        print(f"\n{player.name} wins!")
        print("Final Stats:")
        player.show_stats()
        wizard.show_stats()
        return True
    elif player.health <= 0:
        print(f"\n{wizard.name} wins!")
        print("Final Stats:")
        player.show_stats()
        wizard.show_stats()
        return False
    return None


# ======================================
# WIZARD AI
# ======================================

def handle_wizard_turn(wizard, player):
    # AI turn based on health and remaining ability uses
    print(f"\n{wizard.name}'s turn:")

    # Ongoing effects at start of wizard turn
    if wizard.poison_blade_ticks > 0:
        tick = random.randint(10, 15)
        actual = wizard.take_damage(tick)
        wizard.poison_blade_ticks -= 1
        print(f"Poison seeps into {wizard.name}, dealing {actual} damage!")
        print(f"   Poison ticks remaining: {wizard.poison_blade_ticks}")

    # Handle stun (moved before channeling to prevent regeneration)
    if wizard.stun_duration > 0:
        print(f"{wizard.name} is stunned for {wizard.stun_duration} more turns and cannot act!")
        wizard.stun_duration -= 1
        return

    # Handle channeling completion first
    if wizard.is_channeling:
        wizard.channeling_turns -= 1
        if wizard.channeling_turns <= 0:
            wizard.is_channeling = False
            if wizard.heal_uses > 0:
                wizard.perform_regenerate()
                return
        else:
            return

    # Helper flags
    can_regen = wizard.heal_uses > 0
    can_dark = wizard.dark_magic_uses > 0
    can_shadow = wizard.shadow_bolt_uses > 0
    can_timewarp = wizard.time_warp_uses > 0
    can_curse = wizard.curse_uses > 0

    # 1) Finisher logic: try to secure a kill
    if player.health <= 35:
        if can_dark:
            wizard.cast_dark_magic(player)
            return
        if can_curse and player.health <= 25:
            wizard.perform_curse(player)
            return
        wizard.perform_attack(player)
        return

    # 2) Low-health survival: stall or heal
    if wizard.health <= 45:
        # Prefer stun to buy a turn, especially if not already stunned
        if can_timewarp and player.stun_duration == 0 and random.random() < 0.6:
            wizard.perform_time_warp(player)
            return
        # Then heal if possible
        if can_regen:
            wizard.perform_regenerate()
            return
        # No heals left: use best available damage
        if can_dark:
            wizard.cast_dark_magic(player)
            return
        if can_curse:
            wizard.perform_curse(player)
            return
        wizard.perform_attack(player)
        return

    # 3) Mid-health: mix in specials with some weighting to Shadow Bolt
    if wizard.health <= 90:
        choices = []
        if can_dark:
            choices += ["dark"] * 4
        if can_shadow and can_regen:
            # Prefer Shadow Bolt when a follow-up heal is available
            choices += ["shadow"] * 3
        if can_curse:
            choices += ["curse"] * 2
        choices += ["attack"] * 3
        action = random.choice(choices) if choices else "attack"
        if action == "dark":
            wizard.cast_dark_magic(player)
        elif action == "shadow":
            wizard.cast_shadow_bolt(player)
        elif action == "curse":
            wizard.perform_curse(player)
        else:
            wizard.perform_attack(player)
        return

    # 4) High-health aggression: set up Shadow Bolt + Regenerate when possible
    if can_shadow and can_regen:
        wizard.cast_shadow_bolt(player)
        return
    if can_dark:
        wizard.cast_dark_magic(player)
        return
    if can_curse and random.random() < 0.5:
        wizard.perform_curse(player)
        return
    wizard.perform_attack(player)


# ======================================
# BATTLE LOOP
# ======================================

def battle(player, wizard):
    # Run turn-based battle
    turn_count = 0
    print(f"\n=== Battle Begins: {player.name} vs {wizard.name} ===")
    while player.health > 0 and wizard.health > 0:
        turn_count += 1
        print(f"\n--- Turn {turn_count} ---")
        handle_player_turn(player, wizard)
        if wizard.health <= 0:
            break
        handle_wizard_turn(wizard, player)
        # Automatic wizard regeneration after their turn
        if wizard.health > 0:
            regen = random.randint(2, 6)
            wizard.health = min(wizard.max_health, wizard.health + regen)
            print(f"The {wizard.name} performs a slow recharge, restoring {regen} health!")
        if player.health <= 0:
            break
    return check_victory_condition(player, wizard) or False


# ======================================
# INPUT UTILITIES AND WALKTHROUGH
# ====================================== 

def safe_input(prompt: str) -> str:
    # Handle Ctrl+C / EOF
    try:
        return input(prompt)
    except (EOFError, KeyboardInterrupt):
        print("\nExiting game.")
        sys.exit(0)

def print_walkthrough():
    # Optional walkthrough to explain mechanics and classes
    print("\n=== Walkthrough ===")
    print("- Goal: Defeat the Evil Wizard in a turn-based duel.")
    print("- Turns: You act first each turn, then the Wizard.")
    print("- Actions: Attack (reliable), Special (class abilities), Heal (limited).")
    print("- Warrior: Heavy hits and Defensive Stance reduces next damage by 50%.")
    print("- Mage: Fireball (reliable), Lightning Strike (riskier, stronger).")
    print("- Archer: Multi/Explosive shots and a Stun Shot to skip the Wizard’s turn.")
    print("- Knight: Divine Strike and a strong self-heal (Blessing of Healing).")
    print("- Assassin: Backstab (high burst), Poisoned Blade (DoT), Smoke Bomb (stun).")
    print("- Shaman: Entangling Roots (control), Spirit Summons (damage), Healing Rain (heal).")
    print("- Wizard AI: Uses stuns, curses, heavy magic, and a Shadow Bolt combo that tries to heal next turn.")
    print("- Stuns: 1-turn stuns skip the target's next turn; 2-turn stuns skip the next two turns.")
    print("- Status: Check stats to see health, special attack list, and stun/poison ticks remaining.")
    print("- Tips: Stuns and timing heals are key. Manage ability uses wisely.")
    print("===================\n")


# ======================================
# PLAYER TURN
# ======================================

def handle_player_turn(player, wizard):
    # Handle player turn with input validation
    print(f"\n{player.name}'s turn:")

    # Ongoing effects at start of player turn
    if player.poison_blade_ticks > 0:
        tick = random.randint(10, 15)
        actual = player.take_damage(tick)
        player.poison_blade_ticks -= 1
        print(f"Poison seeps into {player.name}, dealing {actual} damage!")
        print(f"   Poison ticks remaining: {player.poison_blade_ticks}")

    # Handle stun
    if player.stun_duration > 0:
        print(f"{player.name} is stunned for {player.stun_duration} more turns and cannot act!")
        player.stun_duration -= 1
        return

    player.show_stats()
    print("═══════════════ VS ═══════════════")
    wizard.show_stats()
    while True:
        print("\nChoose your action:")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        user_choice = safe_input("Enter 1, 2, or 3: ").strip()

        if user_choice == "1":
            player.perform_attack(wizard)
            break  # Attack always consumes the turn (hit or miss)

        elif user_choice == "2":
            action_done = False

            # Assassin menu
            if isinstance(player, Assassin):
                print("Choose ability: 1. Backstab  2. Poisoned Blade  3. Smoke Bomb")
                sub_choice = safe_input("Enter 1, 2, or 3: ").strip()
                if sub_choice == "1":
                    action_done = player.perform_backstab(wizard)
                elif sub_choice == "2":
                    action_done = player.perform_poisoned_blade(wizard)
                elif sub_choice == "3":
                    action_done = player.perform_smoke_bomb(wizard)
                else:
                    print("Invalid choice!")
                    continue

            # Shaman menu
            elif isinstance(player, Shaman):
                print("Choose ability: 1. Entangling Roots  2. Summon Spirit  3. Healing Rain")
                sub_choice = safe_input("Enter 1, 2, or 3: ").strip()
                if sub_choice == "1":
                    action_done = player.cast_entangling_roots(wizard)
                elif sub_choice == "2":
                    action_done = player.cast_summon_spirit(wizard)
                elif sub_choice == "3":
                    action_done = player.cast_healing_rain()
                else:
                    print("Invalid choice!")
                    continue

            # Existing classes
            elif isinstance(player, Warrior):
                print("Choose ability: 1. Shield Bash  2. Defensive Stance")
                sub_choice = safe_input("Enter 1 or 2: ").strip()
                if sub_choice == "1":
                    action_done = player.perform_shield_bash(wizard)
                elif sub_choice == "2":
                    action_done = player.perform_defensive_stance()
                else:
                    print("Invalid choice!")
                    continue

            elif isinstance(player, Mage):
                print("Choose spell: 1. Fireball  2. Lightning Strike")
                sub_choice = safe_input("Enter 1 or 2: ").strip()
                if sub_choice == "1":
                    action_done = player.cast_fireball(wizard)
                elif sub_choice == "2":
                    action_done = player.cast_lightning_strike(wizard)
                else:
                    print("Invalid choice!")
                    continue

            elif isinstance(player, Archer):
                print("Choose ability: 1. Multi Shot  2. Explosive Shot  3. Stun Shot")
                sub_choice = safe_input("Enter 1, 2, or 3: ").strip()
                if sub_choice == "1":
                    action_done = player.perform_multi_shot(wizard)
                elif sub_choice == "2":
                    action_done = player.perform_explosive_shot(wizard)
                elif sub_choice == "3":
                    action_done = player.perform_stun_shot(wizard)
                else:
                    print("Invalid choice!")
                    continue

            elif isinstance(player, Knight):
                print("Choose ability: 1. Divine Strike  2. Blessing of Healing")
                sub_choice = safe_input("Enter 1 or 2: ").strip()
                if sub_choice == "1":
                    action_done = player.perform_divine_strike(wizard)
                elif sub_choice == "2":
                    action_done = player.perform_blessing_of_healing()
                else:
                    print("Invalid choice!")
                    continue

            if action_done:
                break  # Only end turn if an action actually occurred
            else:
                print("No uses left or action failed. Choose again.")
                continue

        elif user_choice == "3":
            if player.perform_heal():
                break  # Only end turn if heal succeeded
            else:
                continue

        else:
            print("Invalid choice! Please enter 1, 2, or 3.")


# ======================================
# CHARACTER & VICTORY MESSAGE
# ======================================

def main():
    # Start game with class selection
    print("Welcome to Defeat the Wizard!")
    see_help = safe_input("View a quick walkthrough? (y/N): ").strip().lower()
    if see_help == "y":
        print_walkthrough()

    print("Choose your character class:")
    available_classes = {
        "1": ("Warrior", Warrior),
        "2": ("Mage", Mage),
        "3": ("Archer", Archer),
        "4": ("Knight", Knight),
        "5": ("Assassin", Assassin),
        "6": ("Shaman", Shaman),
    }
    for key, (class_name, _) in available_classes.items():
        print(f"{key}. {class_name}")
    while True:
        user_choice = safe_input("Enter 1-6 (or q to quit): ").strip().lower()
        if user_choice == "q":
            print("Goodbye!")
            sys.exit(0)
        if user_choice in available_classes:
            selected_name, selected_class = available_classes[user_choice]
            break
        else:
            print("Invalid choice! Please enter 1-6.")
    selected_player = selected_class(selected_name)
    evil_wizard = EvilWizard("Evil Wizard")
    is_victory = battle(selected_player, evil_wizard)

    if is_victory:
        print("\nCongratulations! You defeated the Evil Wizard!")
    else:
        print("\nYou were defeated by the Evil Wizard. Try again!")


if __name__ == "__main__":
    main()

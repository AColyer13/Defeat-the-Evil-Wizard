======================================
1) Overview
======================================
Defeat the Wizard is a simple, turn-based text RPG. Pick a class, manage abilities and heals, and defeat the Evil Wizard. Consistent messages and clear sections keep the experience readable.

======================================
2) How To Run
======================================
- Run: python finalcode.py
- Quit at class selection: enter q

======================================
3) Game Flow
======================================
- Player turn first, then the Wizard.
- Each turn you choose: Attack, Special, or Heal.
- The Wizard uses AI to pick abilities.
- After the Wizard acts, it slowly recharges a small amount of health.

======================================
4) Status Effects and Mechanics
======================================
- Stun: Target skips its next N turns.
- Poisoned Blade: Wizard takes 3 ticks of 10–15 damage at the start of its turn.
- Defensive Stance: Reduces the next incoming hit by 50% (one-time).
- Channeling (Shadow Bolt): Wizard prepares to regenerate on the following turn.
- Slow Recharge: Wizard restores a small amount of health automatically after its turn.

======================================
5) Code Layout (by section)
======================================
These section headers in the code are formatted with equal-sign bars.

5.1) CHARACTER CLASSES
- Base class Character
  - Common stats, basic attack, unified damage handling, heal, status output.
- Warrior: Shield Bash, Defensive Stance (one-time 50% damage reduction).
- Mage: Fireball, Lightning Strike.
- Archer: Multi Shot, Explosive Shot, Stun Shot.
- Knight: Divine Strike, Blessing of Healing (strong self-heal).
- Assassin: Backstab, Poisoned Blade (DoT), Smoke Bomb (stun).
- Shaman: Entangling Roots (stun), Summon Spirit, Healing Rain.
- EvilWizard: Boss with Dark Magic, Shadow Bolt (channel), Time Warp (stun), Curse, Regenerate.

5.2) VICTORY CHECK / TURN HANDLERS
- check_victory_condition: Prints endgame stats, returns win/loss.
- Helpers used by the battle loop.

5.3) WIZARD AI
- Health-aware decision making:
  - Finisher when player is low.
  - Survival (stun/heal) when wizard is low.
  - Mixed choices at mid health.
  - Shadow Bolt setup when healthy and regenerate is available.
- Handles channeling completion and poison ticks in the right order.

5.4) BATTLE LOOP
- Orchestrates alternating turns.
- Applies the Wizard’s slow recharge after its turn.

5.5) INPUT UTILITIES AND WALKTHROUGH
- safe_input: Graceful handling of Ctrl+C / EOF.
- print_walkthrough: Quick guide to classes and mechanics.

5.6) PLAYER TURN
- Displays current player and wizard stats.
- Validates menu choices and only consumes the turn when an action succeeds.

5.7) CHARACTER & VICTORY MESSAGE (main)
- Class selection, optional walkthrough, battle start, final win/loss message.

======================================
6) Classes and Abilities (details)
======================================
- Warrior:
  - Shield Bash (2): High-damage strike.
  - Defensive Stance (2): Reduces next hit by 50%.
- Mage:
  - Fireball (2): Reliable damage.
  - Lightning Strike (2): Higher variance, risk/reward.
- Archer:
  - Multi Shot (1): Guaranteed hit.
  - Explosive Shot (1): Strong hit, chance to miss.
  - Stun Shot (1): Damage + stun.
- Knight:
  - Divine Strike (2): Strong holy damage.
  - Blessing of Healing (2): Strong self-heal.
- Assassin:
  - Backstab (2): Burst damage.
  - Poisoned Blade (1): Hit + 3 poison ticks.
  - Smoke Bomb (1): Stun.
- Shaman:
  - Entangling Roots (1): 2-turn stun.
  - Summon Spirit (2): Hawk/Wolf/Bear for immediate damage.
  - Healing Rain (1): Strong self-heal.
- Evil Wizard:
  - Dark Magic (2): Guaranteed heavy hit.
  - Shadow Bolt (1): Heavy hit, then channel to heal next time.
  - Time Warp (1): Damage + stun.
  - Curse (2): Guaranteed low damage.
  - Regenerate (3): Restores health; also has small slow recharge after acting.

======================================
7) Uniformity Decisions Applied
======================================
- Wizard stats now use the base Character status display (stun/poison lines).
- Wizard regenerate message shows health as current/max.
- Time Warp message now explicitly notes the stun.
- Removed redundant poison tick field in EvilWizard (base class already has it).
- Fixed a stray “+” in a section divider for consistent headers.

======================================
8) Tips
======================================
- Use stuns to negate Shadow Bolt follow-up heals.
- Time heals to avoid overhealing.
- Manage limited-use abilities for clutch moments.

======================================
9) Troubleshooting
======================================
- If inputs seem stuck, ensure you’re entering the exact menu numbers shown.
- To exit immediately, Ctrl+C or enter q at class selection.

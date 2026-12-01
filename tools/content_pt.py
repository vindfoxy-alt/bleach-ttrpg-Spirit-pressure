from blocks import *

PT = []
a = PT.append

a(PART("Playtest Classes", "Optional and unofficial", "core"))
a(H1("Playtest Classes"))
a(CALL("Unofficial and optional",
       "The four classes in the Player's Handbook are the core game. The two classes in this booklet, <b>Kidō Corps</b> and <b>Hakuda</b>, are <b>playtest material</b>: "
       "optional, less tested, and likely to change. Ask your Game Master before you use one. Nothing in the core books depends on them."))
a(P("Both classes use every rule in the Player's Handbook: Max RP is 2 x level + your Spirit modifier, a short rest restores half your maximum RP plus Hit Dice, "
    "and a Spirit Gate is a minimum level for a strong technique (Chapter 3). Both choose a subclass at 2nd level. "
    "If something feels too strong, too weak or confusing, tell your GM. That is what a playtest is for."))
a(H3("Which one is for you?"))
a(TBL(["Class", "You are", "Spirit ability", "Hit Die", "Plays like"],
      [["Kidō Corps", "A full Kidō caster: scholar, barrier-keeper, artillery", "Wisdom", "d8", "Fragile, many spells, the best Kidō list in the game"],
       ["Hakuda", "An unarmed fighter: flash steps, pressure points, fists wrapped in reiatsu", "Strength or Dexterity", "d10", "Fast, mobile, no weapon needed"]],
      [26, 54, 28, 16, 36]))

# =============================================================== KIDO CORPS
a(PB())
a(H1("Kidō Corps"))
a(P("<i>Where other Soul Reapers cast Kidō between sword strokes, you have given your life to it. You know the chants by heart, the "
    "cut versions, the full versions and the order they weave in. You hold the line with a barrier or break it with a blast.</i>"))
a(H2("Class Traits"))
a(TBL(["Trait", "Value"],
      [["Hit Die", "d8 per Kidō Corps level"],
       ["Hit Points at 1st level", "8 + Constitution modifier"],
       ["Hit Points at higher levels", "d8 (or 5) + Constitution modifier per level"],
       ["Spirit ability", "Wisdom (for Kidō DC, attack bonus, RP and class features)"],
       ["Armor", "Light armor"],
       ["Weapons", "Simple weapons, the Corps sidearm"],
       ["Saving throws", "Wisdom, Intelligence"],
       ["Skills", "Choose 3 from Insight, Investigation, Medicine, Perception, Persuasion, Reiatsu Sensing, Spirit Lore, History"]],
      [50, 110]))
a(H3("Starting Equipment"))
a(P("A Corps uniform (AC 11 + DEX), a tanto (the Corps sidearm), a Kidō primer (focus), two Soul Pills and 15 coins. Or take 80 coins and buy gear (Chapter 9)."))
a(H2("Class Table"))
a(TBL(["Lvl", "Prof", "Features", "Kidō known", "Max tier"],
      [["1", "+2", "Kidō Training, Corps Sidearm", "3", "1"],
       ["2", "+2", "Division (subclass)", "3", "1"],
       ["3", "+2", "Disciplined Chanting", "4", "2"],
       ["4", "+2", "Ability Score Improvement", "4", "2"],
       ["5", "+3", "Reiatsu Reservoir", "5", "3"],
       ["6", "+3", "Subclass feature", "5", "3"],
       ["7", "+3", "Seamless Weave", "6", "3"],
       ["8", "+3", "Ability Score Improvement", "6", "3"],
       ["9", "+4", "Spirit Surge", "7", "4"],
       ["10", "+4", "Quick Ward", "7", "4"],
       ["11", "+4", "Subclass feature", "8", "4"],
       ["12", "+4", "Ability Score Improvement", "8", "4"],
       ["13", "+5", "Master Incantation", "9", "5"],
       ["14", "+5", "Steady Voice", "9", "5"],
       ["15", "+5", "Archivist", "10", "5"],
       ["16", "+5", "Ability Score Improvement", "10", "5"],
       ["17", "+6", "Subclass feature", "11", "5"],
       ["18", "+6", "Overflowing Reiatsu", "11", "5"],
       ["19", "+6", "Ability Score Improvement", "12", "5"],
       ["20", "+6", "Grand Kidō Master (capstone)", "12", "5"]],
      [12, 14, 80, 28, 22]))
a(H2("Class Features"))
a(FEAT("1st: Kidō Training", "You learn incantation magic. Your <b>Kidō save DC</b> = 8 + proficiency bonus + Wisdom modifier, and your <b>Kidō attack bonus</b> = proficiency bonus + Wisdom modifier. "
       "You know the number of Kidō shown in the class table (more and sooner than a Soul Reaper), and you may replace one each time you gain a level. All Kidō rules in Chapter 10 apply: three voices, weaving, RP costs and Forbidden Kidō."))
a(FEAT("1st: Corps Sidearm", "A tanto is a light finesse melee weapon (1d6 slashing) that counts as spiritual. You are proficient with it. You have no Extra Attack: your strength is Kidō."))
a(FEAT("2nd: Division", "Choose a subclass (below). Your division shapes how you use Kidō."))
a(FEAT("3rd: Disciplined Chanting", "You may cut chant a Kidō of tier 1 to 4 (not only 1 to 3), and you can cut chant <b>twice</b> per turn instead of once."))
a(FEAT("5th: Reiatsu Reservoir", "Your maximum RP increases by half your Kidō Corps level (rounded down). It keeps rising as you level."))
a(FEAT("7th: Seamless Weave", "Once per turn, when you weave a Kidō (cast a second school in the same turn), it also costs 1 RP less (minimum 1)."))
a(FEAT("9th: Spirit Surge", "Once per short rest, as a bonus action, regain RP equal to your Kidō Corps level."))
a(FEAT("10th: Quick Ward", "Once per short rest, you can cast Seki as a reaction without spending RP."))
a(FEAT("13th: Master Incantation", "Full chanting a Kidō of tier 1 to 3 no longer costs the extra +1 RP."))
a(FEAT("14th: Steady Voice", "You have advantage on saving throws against being silenced, deafened, or having your Kidō countered or suppressed, and you may cast Kidō with the Spoken requirement while gagged (the sound is in your spirit, not your throat)."))
a(FEAT("15th: Archivist (Spirit Gate 12)", "You may learn one Forbidden Kidō of tier 5 or lower without a master's teaching. Tier 6 Forbidden Kidō still need level 17 and your GM's blessing."))
a(FEAT("18th: Overflowing Reiatsu", "When you roll initiative and have fewer than half your maximum RP, regain RP equal to half your maximum. Once per long rest."))
a(FEAT("20th: Grand Kidō Master (capstone, Spirit Gate 16)", "Once per long rest, cast one Kidō you know of tier 5 or lower with no RP cost, always full chanted for free. "
       "Your Kidō save DC and Kidō attack bonus each increase by 1."))
a(H2("Kidō Corps Divisions (subclasses)"))
a(P("Your division is the school of Kidō you serve. You choose at 2nd level."))
a(H3("Tessai: Hadō Grandmaster"))
a(P("<i>The Great Kidō Chief of the Corps: a calm giant whose Hadō never needs a long chant. You are the artillery.</i>"))
a(FEAT("2nd: Hadō Mastery", "Your Hadō add your Wisdom modifier to damage. Once per short rest, when you roll damage for a Hadō, you can reroll any number of the dice that rolled 1 or 2 and keep the new rolls."))
a(FEAT("6th: Wide Hadō", "Your area Hadō (spheres, cones, lines and Ōkasen-type bursts) gain +5 feet of size (radius, length or cone length), and you may choose up to your Wisdom modifier creatures in the area to be unharmed."))
a(FEAT("11th: Rapid Chant", "Once per turn, a Hadō of tier 1 to 3 you cast with cut chant keeps its full damage dice (it does not lose one die)."))
a(FEAT("17th: Grandmaster's Blast", "Your Hadō ignore resistance to their damage type. Once per long rest, when you cast a Hadō, you can double its damage dice (before the full chant bonus)."))
a(H3("Hachigen: Barrier Warden"))
a(P("<i>The Corps' great barrier-master, who can wall off a world. You are the one who makes sure everyone else goes home.</i>"))
a(FEAT("2nd: Barrier Adept", "The Kidō save DC of your Bakudō increases by 1. When you cast Enkōsen or Spirit Mending on an ally, add your Wisdom modifier to the temporary HP or healing again."))
a(FEAT("6th: Extended Ward", "You can cast Seki on an ally within 30 feet as a reaction when that ally is targeted. When you cast Danku, the wall can be a 15 foot arc around an ally instead of a flat wall."))
a(FEAT("11th: Hachigen's Wall", "Danku becomes a 20 by 20 foot wall with 100 HP, and your allies can move through it freely. Casting Danku costs 1 RP less (minimum 1)."))
a(FEAT("17th: Absolute Seal", "Creatures have disadvantage on saves against your Bakudō. Once per long rest, a creature Bound by your Bakudō cannot be freed by a Strength check until the end of its next turn."))

# =============================================================== HAKUDA
a(PB())
a(H1("Hakuda"))
a(P("<i>You do not need a blade. Your body is the weapon: trained in the old art of hand-to-hand, fast enough to leave an afterimage and "
    "quiet enough to end a fight before it begins. Hakuda are masters of the flash step and the pressure point.</i>"))
a(H2("Class Traits"))
a(TBL(["Trait", "Value"],
      [["Hit Die", "d10 per Hakuda level"],
       ["Hit Points at 1st level", "10 + Constitution modifier"],
       ["Hit Points at higher levels", "d10 (or 6) + Constitution modifier per level"],
       ["Spirit ability", "Strength or Dexterity, whichever is higher (for RP and class features)"],
       ["Armor", "None, or Open Hand Guard (see below). You gain no benefit from armor or shields."],
       ["Weapons", "Simple weapons, unarmed strikes"],
       ["Saving throws", "Strength, Dexterity"],
       ["Skills", "Choose 2 from Acrobatics, Athletics, Hakuda, Hōhō, Insight, Intimidation, Perception, Reiatsu Sensing, Stealth"]],
      [50, 110]))
a(H3("Starting Equipment"))
a(P("A simple wrapped uniform, a pair of hand wraps (focus), two Soul Pills and 10 coins. Or take 50 coins and buy gear (Chapter 9)."))
a(H2("Class Table"))
a(TBL(["Lvl", "Prof", "Features", "Fist die"],
      [["1", "+2", "Fist of Spirit, Open Hand Guard, Follow-Through", "d6"],
       ["2", "+2", "Style (subclass)", "d6"],
       ["3", "+2", "Reiatsu Fist, Deflect Blow", "d6"],
       ["4", "+2", "Ability Score Improvement", "d6"],
       ["5", "+3", "Extra Attack, Pressure Point", "d8"],
       ["6", "+3", "Subclass feature", "d8"],
       ["7", "+3", "Slipping Hand", "d8"],
       ["8", "+3", "Ability Score Improvement", "d8"],
       ["9", "+4", "Shunkō", "d8"],
       ["10", "+4", "Tempered Body", "d8"],
       ["11", "+4", "Subclass feature", "d10"],
       ["12", "+4", "Ability Score Improvement", "d10"],
       ["13", "+5", "Reiatsu Reserve", "d10"],
       ["14", "+5", "Three Strikes", "d10"],
       ["15", "+5", "Iron Body", "d10"],
       ["16", "+5", "Ability Score Improvement", "d10"],
       ["17", "+6", "Subclass feature", "d12"],
       ["18", "+6", "Unbroken Rhythm", "d12"],
       ["19", "+6", "Ability Score Improvement", "d12"],
       ["20", "+6", "Peak of Hakuda (capstone)", "d12"]],
      [12, 14, 100, 24]))
a(H2("Class Features"))
a(FEAT("1st: Fist of Spirit", "Your unarmed strikes deal the damage in the Fist die column (see table) of <b>force</b> damage, count as spiritual, and harm Spiritual creatures fully. "
       "You use your Spirit ability (Strength or Dexterity) for their attack and damage rolls. You are proficient with them."))
a(FEAT("1st: Open Hand Guard", "While you wear no armor and carry no shield, your AC is 11 + your Dexterity modifier. It becomes 12 + DEX at 11th level."))
a(FEAT("1st: Follow-Through", "When you take the Attack action and make an unarmed strike, you can make one more unarmed strike as a bonus action."))
a(FEAT("2nd: Style", "Choose a subclass (below). Your style defines how you move and what your fists carry."))
a(FEAT("3rd: Reiatsu Fist", "When you hit with an unarmed strike, you may spend up to your proficiency bonus in RP. Each RP spent adds 1d6 force damage to that hit."))
a(FEAT("3rd: Deflect Blow", "When you are hit by an attack, use your reaction and spend 1 RP to reduce the damage by 1d10 + your Spirit modifier + your Hakuda level. If this reduces it to 0, you may make one unarmed strike against the attacker if it is within 5 feet."))
a(FEAT("5th: Extra Attack", "When you take the Attack action, you can attack twice (the Follow-Through strike is still available)."))
a(FEAT("5th: Pressure Point", "When you hit with an unarmed strike, you may spend 2 RP. The target makes a Constitution save (DC 8 + proficiency + Spirit modifier). On a failure it cannot take reactions and its speed becomes 0 until the end of your next turn."))
a(FEAT("7th: Slipping Hand", "When you are subject to an effect that allows a Dexterity saving throw for half damage, you take no damage on a success and half damage on a failure."))
a(FEAT("9th: Shunkō (Spirit Gate 12)", "As a bonus action, spend 4 RP (once per short rest): for 1 minute your reiatsu wraps your arms and back. Your unarmed strikes deal an extra 1d6 force damage, you gain +2 AC, and Follow-Through costs no bonus action (you make the extra strike as part of the Attack action). "
       "It ends if you fall unconscious."))
a(FEAT("10th: Tempered Body", "Once per short rest, as a bonus action, regain 1d10 + your Hakuda level hit points."))
a(FEAT("13th: Reiatsu Reserve", "Your maximum RP increases by 5."))
a(FEAT("14th: Three Strikes", "You can attack three times when you take the Attack action."))
a(FEAT("15th: Iron Body", "You have resistance to nonmagical bludgeoning, piercing and slashing damage. You do not suffer from a hostile Spiritual creature's half-damage defenses against your unarmed strikes."))
a(FEAT("18th: Unbroken Rhythm", "When you roll initiative and have fewer than half your maximum RP, regain RP equal to half your maximum. Once per long rest."))
a(FEAT("20th: Peak of Hakuda (capstone, Spirit Gate 16)", "You may use Shunkō once per short rest at no RP cost. While Shunkō is active, your unarmed strikes score a critical hit on a 19 or 20 and Pressure Point costs 0 RP."))
a(H2("Hakuda Styles (subclasses)"))
a(P("Your style defines your approach to the fight. You choose at 2nd level."))
a(H3("Flash Step: Striker"))
a(P("<i>The Goddess of Flash. You are everywhere, and nothing is behind you.</i>"))
a(FEAT("2nd: Flash Strike", "If you move at least 15 feet in a straight line toward a creature before hitting it with an unarmed strike on the same turn, that hit deals an extra 1d6 force damage (2d6 at 11th level). "
       "As a bonus action, spend 1 RP to move up to your speed without provoking opportunity attacks."))
a(FEAT("6th: Afterimage", "When a creature you can see attacks you, you can use your reaction and spend 1 RP to impose disadvantage on the attack, then move up to 10 feet without provoking opportunity attacks."))
a(FEAT("11th: Flash Burst", "While Shunkō is active, your speed increases by 20 feet and the extra damage of Flash Strike becomes 3d6. You can use Flash Step (the bonus action above) for 0 RP once per turn."))
a(FEAT("17th: Dance of a Hundred Strikes", "Once per long rest, spend 6 RP: take the Attack action and make up to six unarmed strikes, each against any creature within reach as you move up to your speed between the strikes without provoking opportunity attacks. "
       "Each strike uses your normal attack roll."))
a(H3("Stealth Force: Assassin"))
a(P("<i>The silent executioner of the Gotei. You do not fight twice: the first strike is the fight.</i>"))
a(FEAT("2nd: Assassin's Sting", "Once per turn, when you hit with an unarmed strike against a creature that is surprised, is not aware of you, or that you attack with advantage, the hit deals an extra 2d6 force damage (3d6 at 11th, 4d6 at 17th). "
       "You can take the Hide action as a bonus action."))
a(FEAT("6th: Suzumebachi", "When you hit a creature with an unarmed strike, you may spend 3 RP to mark it with a double sting. The next time you hit that creature (within 1 minute) with an unarmed strike, the mark is consumed and the hit deals an extra 4d6 force damage (6d6 at 11th, 8d6 at 17th). You can have only one creature marked at a time."))
a(FEAT("11th: Jakuhō Raikōben (Spirit Gate 14)", "Once per long rest, as an action, spend 6 RP to fire a bolt of compressed reiatsu at a creature within 120 feet. Make a ranged attack roll using your Spirit modifier; on a hit it takes 8d10 force damage and cannot take reactions until the start of your next turn."))
a(FEAT("17th: Silent Death", "When you hit a creature that cannot see you, you score a critical hit on a 19 or 20, and the dice of Assassin's Sting become d8s."))

a(H2("Feedback"))
a(P("Playtest material improves with use. After your session, note: what felt great, what felt dull or confusing, anything that felt too strong or too weak, and how many sessions you played at which levels. "
    "Tell your GM, and share your notes with the table."))

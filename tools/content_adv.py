from blocks import *

ADV = []
a = ADV.append

a(PART("The Lantern Night", "A one-shot for 3 to 5 players at level 5", "core"))
a(H1("1. Overview"))
a(P("<i>Once a year the town of Kurenai floats ten thousand paper lanterns down the river, one for every name the living want the dead to hear. On this night the border between the worlds is thin. Someone has noticed.</i>"))
a(P("<b>The Lantern Night</b> is a complete one-shot for 3 to 5 players of <b>level 5</b>, about 4 hours. It uses only the Player's Handbook and the Game Master's Guide. "
    "It has two fights, one investigation, one social scene and a finale where the players' earlier choices change how hard the boss fight is. "
    "Read this chapter first, then run the scenes in order. Anything in <i>italics</i> is meant to be read aloud."))
a(H2("The Story in One Minute"))
a(P("<b>Sōta Hayami</b>, the gentle caretaker of the riverside shrine, was once a Kidō Corps adept who was passed over for a seat. He has spent six years building a quiet plan: "
    "bind the festival lanterns into a ring, drink the reishi of ten thousand prayers, and use it to feed a sealed <b>Menos-Class Hollow</b> that he believes he can leash and use to win back his rank. "
    "He hired a Fullbringer thief, <b>Kaede Orui</b>, and a handful of thugs to steal the lanterns with the strongest prayers. The party must find out who is behind the thefts, cut the ring and stop the Menos before it breaks free."))
a(TBL(["Scene", "Type", "Time", "What happens"],
      [["1. The River of Lanterns", "Social, exploration", "40 min", "Meet the town, find three clues, watch a lantern go dark."],
       ["2. Thieves in the Crowd", "Combat (Medium)", "40 min", "Chase and fight Kaede and her crew in the festival crowd."],
       ["3. The Shrine Path", "Investigation, puzzle", "50 min", "Follow the ring of lanterns and cut its three anchors."],
       ["4. The Sealed Hall", "Boss (Hard)", "60 min", "Face Hayami and the Menos. The anchors you cut matter here."],
       ["5. Dawn", "Epilogue", "10 min", "Consequences, rewards, hooks."]], [30, 28, 16, 66]))
a(H2("Cast"))
a(FEAT("Sōta Hayami, shrine caretaker (villain)", "<b>Looks:</b> a tidy man in his fifties, grey at the temples, always carrying a broom. <b>Wants:</b> the rank he was denied. <b>Believes:</b> he is protecting the town, and that ten thousand prayers are a small price. "
       "<b>Plays as:</b> Kidō Corps Adept (Game Master's Guide, Tier 2) with 80 HP, AC 15. <b>Voice:</b> soft, apologetic, never raises his voice."))
a(FEAT("Kaede Orui, Fullbringer thief (rival, can switch sides)", "<b>Looks:</b> a teenager in a festival yukata with a camera bag. Her Fullbring is the camera. <b>Wants:</b> money for her sick brother's care; she was told the lanterns would be returned. "
       "<b>Plays as:</b> Fullbring Thief (Tier 2). <b>Voice:</b> fast, joking, scared underneath."))
a(FEAT("Mayor Tsubaki (quest giver)", "A cheerful organiser who is mostly worried about the fireworks permit. She asks the party to watch the river because \"the lanterns keep going out.\""))
a(FEAT("Old Man Ren (informant)", "Sells river-lantern kits. Sees spirits faintly. Knows Hayami well and will say \"he stopped sweeping the east steps six years ago\", a clue he does not understand."))

a(H1("2. Getting the Party Involved"))
a(P("The party are spirit-workers on duty in Kurenai on festival night. Give each player one reason to be at the river. Players can pick one, or you can hand them out."))
a(TBL(["Class", "Why you are here"],
      [["Soul Reaper", "Your captain ordered a quiet patrol. The border here has held for years, and tonight the reishi readings are strange."],
       ["Quincy", "Your family's old ledger lists this river as a place where a hollow was sealed, not killed."],
       ["Hollowborn", "The lanterns hurt to look at and call to you. Something under the river is calling too."],
       ["Fullbringer", "Your bond object is a lantern, a gift from a person who died. It went dark an hour ago and you want to know why."]], [34, 126]))
a(CALL("Make It Personal", "Ask each player for one name they would write on a lantern. Write them down. In Scene 3 an anchor lantern carries one of those names, and when the party breaks it, it matters."))

a(H1("3. Scenes"))
a(H2("Scene 1: The River of Lanterns"))
a(CALL("Quick Notes: Scene 1", "<b>Goal:</b> find 3 clues. <b>Where:</b> festival by the river, evening. <b>Key people:</b> Mayor Tsubaki, Old Man Ren. <b>DCs:</b> Investigation 12, Spirit Lore 13, Medicine 14, Insight 12. <b>Ends when:</b> one clue found or 40 minutes pass. <b>If stuck:</b> Ren walks up and tells them about the east steps."))
a(P("<i>Paper lights crowd the water until the river looks like a second sky. Children laugh, grandmothers murmur names, and one by one, a handful of lanterns near the east bank gutter and go out as if someone had pinched them.</i>"))
a(P("Let the players wander the festival and talk to people. They need to find <b>three clues</b>. Each clue is found by a skill check or by talking to the right NPC. Nobody needs all three, but each unlocks an edge later."))
a(TBL(["Clue", "How to find it", "What it gives"],
      [["The dark lanterns all carried prayers for the dead of a single year (six years ago).", "Mayor Tsubaki; or DC 12 Investigation on the dark lanterns.", "You know the thieves are choosing prayers on purpose. In Scene 3 you know the three anchors."],
       ["The dark lanterns' paper is cold and the ink has been drained, not burned.", "DC 13 Spirit Lore or DC 14 Medicine on a dark lantern.", "You recognise a Bakudō ring. In Scene 3 you may cut an anchor with one fewer skill check."],
       ["Old Man Ren: Hayami has stopped sweeping the east steps for six years.", "Talk to Ren, or DC 12 Insight on the stall owners.", "Points you to the shrine. In Scene 4 you arrive before Hayami finishes his chant."]], [52, 52, 56]))
a(P("<b>Ending the scene:</b> when the players have found at least one clue, or after 40 minutes, a lantern near them bursts into white fire and a figure with a camera slips out of the crowd, clutching a bag of lanterns. Roll initiative."))
a(CALL("Pacing Tip", "This is a roleplaying scene. Do not rush it. Give every player one meaningful interaction before the thief appears."))

a(H2("Scene 2: Thieves in the Crowd (Medium)"))
a(CALL("Quick Notes: Scene 2", "<b>Goal:</b> catch Kaede or stop her escaping. <b>Foes:</b> Kaede + 4 Gang Thugs (Medium). <b>She escapes:</b> at the river road, about 100 ft away. <b>Turn her:</b> Persuasion DC 14 (12 if you know her brother). <b>If it drags:</b> thugs flee at half; Kaede uses her flash (DC 14 Con or blinded) and runs."))
a(P("<b>Enemies:</b> <b>Kaede Orui</b> (Fullbring Thief) and <b>four Gang Thugs</b> (Tier 1 mooks). That is 2 + 2 = 4 Threat Points, a Medium fight for four players. "
    "Add one thug per extra player, remove one per missing player."))
a(P("<b>The battlefield:</b> a market street 60 feet long. Stalls, strings of lights and a food cart (fire spreads, DC 12 Dexterity save, 1d6 fire). "
    "Bystanders are everywhere: any area attack that hits a stall risks a bystander, and players should feel that. Kaede wants to <i>run</i>, not fight. "
    "On her turn she uses Boost to move 20 feet farther and slips behind a stall. Thugs try to keep the party off her."))
a(BL(["<b>Chase rule:</b> if Kaede reaches the river road at the end of the street (about 100 feet), she escapes, taking the lanterns. The party must then follow the trail in Scene 3 without the Scene 1 clue bonus.",
      "<b>Capture:</b> at 0 HP, or if she is Bound, Kaede surrenders. If she is dropped, a thug drags her away.",
      "<b>Turn her:</b> as a free action in melee, a player may spend a full turn talking. DC 14 Persuasion (DC 12 if the player knows her brother's story from Scene 1). On a success she stops fighting and tells you where the lanterns were taken, and which three are anchors, which counts as all three clues."]))
a(P("<b>Tuning:</b> if the fight runs long, the thugs flee at half their number. If the party is struggling, Kaede throws her camera flash (all creatures within 15 feet, DC 14 Constitution save or blinded until the end of their next turn) and runs."))

a(H2("Scene 3: The Shrine Path"))
a(CALL("Quick Notes: Scene 3", "<b>Goal:</b> cut the 3 anchors (optional). <b>Name Lantern:</b> Spirit Lore 13 + Sleight of Hand 13; boss loses 30 HP. <b>Stone Lantern:</b> Str 14 or Intimidation 14; Cero recharges only on 6. <b>Lantern of Names:</b> Insight 15; Hayami starts Dazed. <b>Failing by 5+ or dithering:</b> two Stray Spirits attack. <b>Read the name aloud.</b>"))
a(P("<i>A single line of lanterns climbs the hill toward the shrine, unlit, each swaying as if breathing. At the top a stone gate is wreathed in white mist.</i>"))
a(P("Hayami's ring has <b>three anchor lanterns</b> on the path. Each one is a normal-looking lantern with a spirit-thread that runs into the shrine. Cutting an anchor weakens the boss. "
    "They can be found in any order. The party does not have to cut them all: time is short, and every extra minute they spend here, Hayami finishes his chant."))
a(TBL(["Anchor", "Where", "How to cut it", "Boss effect if cut"],
      [["The Name Lantern", "At the foot of the path, hidden in the river reeds. Carries one of the players' names.", "DC 13 Spirit Lore to find the thread, then DC 13 Dexterity (Sleight of Hand) to cut it. A Kidō (Geki, Sai) cuts it automatically.", "The Menos loses 30 HP."],
       ["The Stone Lantern", "Halfway up, in a roofed shrine of stone lanterns.", "Strength DC 14 to topple it, or Charisma (Intimidation) DC 14 to make the guardian spirit step aside.", "The Menos's Cero recharges only on a 6."],
       ["The Lantern of Names", "At the gate. Hundreds of tiny prayer slips.", "DC 15 Wisdom (Insight) to find the slip that is not a prayer. Cutting it needs a Kidō or a blessed weapon (any weapon, DC 12 Arcana).", "Hayami loses his first Kidō cast (he starts the fight Dazed for one round)."]], [30, 40, 60, 30]))
a(P("<b>Complications:</b> each time the party fails a check by 5 or more, or spends more than five minutes dithering, a <b>Stray Spirit</b> swarm (two Stray Spirits) emerges from a lantern and attacks. If the party has Kaede with them, she helps cut one anchor (automatic success) but is afraid and stays out of the fight."))
a(CALL("The Heart of the Scene", "When the party finds the Name Lantern, read the name aloud. Tell the player: the name is glowing. Hayami is not only stealing reishi. He is stealing grief. Let that sink in before the fight."))

a(H2("Scene 4: The Sealed Hall (Hard)"))
a(CALL("Quick Notes: Scene 4", "<b>Goal:</b> stop the Menos and Hayami. <b>Foes:</b> Menos-Class Hollow (120 HP) + Hayami (80 HP). <b>Menos first turn:</b> Claws only, on an adjacent creature. <b>Ring:</b> Menos regains 10 HP a turn until 3 lantern-snuffing actions (DC 14). <b>Hayami at half HP:</b> pays a Toll, takes 2d6. <b>Talk him down:</b> Persuasion 16 (14 with the name). <b>Safety net:</b> Kaede rings the bell, once."))
a(P("<i>The hall behind the shrine is carved into the hillside. In its centre a circle of lanterns burns white, and inside it a huge shape is slowly forcing its mask through the stone floor. Hayami stands over it with his broom in one hand and a seal tag in the other.</i>"))
a(P("<b>Enemies:</b> <b>Menos-Class Hollow</b> (boss, 4 Threat) and <b>Hayami</b> (Kidō Corps Adept, elite, 2 Threat). That is 6 Threat Points, a Hard fight for four players."))
a(BL(["<b>Starting position:</b> Hayami is at the back of the circle, 30 feet from the Menos. The Menos is half out of the floor and has not yet fully woken: its first turn it can only use its Claws against a creature adjacent to it.",
      "<b>Hayami's goal:</b> keep the Menos alive and fed. He casts Kidō on the party and tries to keep them out of the circle. At half HP, he pays a Toll (as a Forbidden Kidō): he gains advantage on his next two Kidō attacks and takes 2d6 damage.",
      "<b>The ring:</b> while any lantern in the circle stays lit, the Menos regains 10 HP at the start of its turn. A player may spend an action to snuff the lanterns (DC 14 Dexterity or any Kidō). After three actions the ring goes dark and the Menos stops regenerating.",
      "<b>Anchors you cut:</b> apply the effects from Scene 3. If the party cut all three, the ring is already flickering: start the Menos at 90 HP and let the first lantern go out on round 1."]))
a(H3("Ending the fight"))
a(BL(["<b>Kill the Menos:</b> the ring collapses and Hayami is left shaking, aware of what he has done.",
      "<b>Talk Hayami down:</b> a successful DC 16 Persuasion check on his turn (with the name from the Name Lantern, DC 14) makes him drop the tag. The Menos is still there, but the ring can no longer feed it, and it loses its regeneration permanently.",
      "<b>Seal the Menos again:</b> a Soul Reaper, Quincy or Kidō user can re-seal it with the tag. DC 15 Spirit Lore plus a Kidō or a cut of the seal thread; it takes a full action and the Menos gets a final Cero in return."]))
a(CALL("If It Goes Badly", "If two or more players are down at the end of round 3, Kaede (if she was turned) returns with an old shrine bell and rings it. All hollows in the hall must make a DC 14 Wisdom save or lose their next turn. Use it only once."))

a(H2("Scene 5: Dawn"))
a(CALL("Quick Notes: Scene 5", "<b>Goal:</b> wrap up in 10 minutes. <b>Ask:</b> what happens to Hayami and Kaede? <b>Reward:</b> one uncommon relic each; a rare relic if all 3 anchors were cut. <b>Level:</b> 6 if you continue. Finish on the lantern with the player's name."))
a(P("<i>The lanterns are still on the river. Most of them have burned down, but a few drift on in the grey light. Somewhere, a bell rings once.</i>"))
a(BL(["<b>If Hayami is alive:</b> he is taken by the Swordsmen's Order and sentenced. He may write to the party from his cell. If you want a returning villain, he asks the party for one thing: to visit the river once a year.",
      "<b>If Kaede was turned:</b> she gets a lighter sentence and becomes a contact in the Fullbringer scene. If not, she is still on the run, with a bounty.",
      "<b>If the Name Lantern was cut:</b> the player whose name was on it is the one who gets to relight it. This is a good place for a short roleplay moment.",
      "<b>Rewards:</b> every player may take one <b>uncommon relic</b>. If the party cut all three anchors, add one <b>rare relic</b> to the party. The party reaches level 6 if you are continuing, or ends here if this is a one-shot."]))

a(H1("4. Running the Adventure"))
a(H2("Scaling the Fights"))
a(TBL(["Players", "Scene 2 (Medium)", "Scene 4 (Hard)"],
      [["3", "Kaede + 2 thugs", "Menos with 100 HP, Hayami with 60 HP"],
       ["4", "Kaede + 4 thugs", "Menos (120 HP), Hayami (80 HP)"],
       ["5", "Kaede + 6 thugs", "Menos (120 HP) and a second Kidō Corps Adept (Hayami's apprentice)"]], [24, 54, 82]))
a(H2("Why It Works"))
a(BL(["<b>The villain is sympathetic.</b> Hayami thinks he is a protector. Players who talk to him early will understand him by the finale, which makes the choice at the end matter.",
      "<b>The anchors are optional.</b> Players who explore get an easier boss fight. Players who rush get a harder one. Both are fine.",
      "<b>Kaede is a mirror.</b> She is a player-level character on the wrong side of a small mistake. Turning her is rewarded but never required.",
      "<b>The grief is real.</b> The festival is about names. Let the players write their own, and use them."]))
a(H2("Tips for the Game Master"))
a(BL(["Describe lanterns constantly: the light, the sound of paper, the smell of river water. The setting does half the work.",
      "If the party skips Scene 1, give them the three clues anyway when Kaede is caught, but with no bonuses.",
      "If someone wants to fight Hayami in Scene 3, let them: he flees to the hall and the party arrives with all the anchors uncut.",
      "Keep the clock visible. \"The ring is half full\" is a good way to say time is passing without stopping the story."]))
a(CALL("Next Session Hooks", "The Menos was sealed here by a Quincy ancestor, and the seal had a second half. Who has the other tag? Hayami's rank was denied by a captain who has never explained why. Kaede's brother is not sick from nothing."))

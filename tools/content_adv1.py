from blocks import *

ADV1 = []
a = ADV1.append

a(PART("The Last Train", "A first adventure for 3 to 5 players, levels 1 to 2", "core"))
a(H1("1. Overview"))
a(P("<i>Every night at 11:40 a train pulls into Aoba Station. The station has been closed for thirty years. Nobody gets off, and nobody ever gets on. Tonight, you are the ones waiting on the platform.</i>"))
a(P("<b>The Last Train</b> is a first adventure for 3 to 5 players, <b>level 1</b>, about <b>2.5 hours</b>. It is built for a table where nobody has played before, so it starts gently, teaches the rules one at a time and has the party <b>level up to 2</b> halfway through. "
    "That is when players choose their <b>subclass</b>, the big moment of the character. When the adventure ends, the party is ready for <i>The Lantern Night</i> after one or two more short sessions. "
    "You need the Player's Handbook and the Game Master's Guide. Anything in <i>italics</i> is meant to be read aloud."))
a(H2("The Story in One Minute"))
a(P("<b>Mr. Tanabe</b> was the station's conductor and died on the last train, thirty years ago. He cannot move on, so he keeps the 11:40 running, hoping someone will board. "
    "Lost souls drift to the station because they see a light and a train. A <b>Fisher Hollow</b> has noticed and moved into the old train, ringing Tanabe's bell to lure souls close so it can eat them. "
    "The party have been sent by their senior, <b>Senpai Mori</b>, for a simple first job: guide the lost souls on and find out what is making the noise. "
    "They calm the spirits, find Tanabe's lost watch and face the Fisher on the last train."))
a(TBL(["Scene", "Type", "Time", "What happens"],
      [["1. The Briefing", "Roleplay", "15 min", "Meet Senpai Mori, get the job, walk to the station."],
       ["2. The Platform", "Combat (Easy)", "25 min", "Three Stray Spirits. The first fight: nothing is explained twice."],
       ["3. The Waiting Room", "Social, exploration", "35 min", "Meet Tanabe, calm the spirits, find the watch, learn about the bell."],
       ["Level up", "Break", "15 min", "Everyone reaches level 2 and picks a subclass."],
       ["4. The Last Train", "Combat (Medium)", "40 min", "The Fisher Hollow and two Stray Spirits on the train."],
       ["5. The Last Stop", "Epilogue", "15 min", "Guide Tanabe on. Reward and next steps."]], [30, 28, 16, 66]))
a(H2("Cast"))
a(FEAT("Senpai Mori (quest giver)", "A tired but kind Soul Reaper in her thirties who has been told to \"take the new people on a safe job\". She stays at the town's edge, so she is not at the station. She is happy to answer questions and gives each player a small gift: a lucky charm that does nothing but remind them they are not alone."))
a(FEAT("Mr. Tanabe (ghost conductor)", "Polite, tidy, always checking his missing pocket watch. <b>Voice:</b> old-fashioned and warm. He wants three things: to find his watch, to see the last train leave safely and to stop worrying. He is not a threat."))
a(FEAT("The Fisher Hollow (villain)", "A hunched Hollow with a long fishing-line tendril and a bell hanging from its neck. It is cunning but not clever. Use the <b>Fisher Hollow</b> stat block (Game Master's Guide, Tier 1)."))
a(FEAT("The Stray Spirits (lost souls)", "Pale, quiet figures. Some are frightened, some are angry. Three of them (the ones in Scene 2) have been fed on by the Fisher and are hostile. The rest in the waiting room are calm and wait to be guided on."))

a(H1("2. Before You Start"))
a(H2("Characters"))
a(P("Use the <b>level 1 sample characters</b> on the website (one per class), or let players build their own in the creator. Every player should have a name and a reason to be here. If the players have not decided, give them one: \"You are the newest Soul Reapers, Quincy, Hollowborn or Fullbringers on this night shift.\""))
a(H2("Teach as You Go"))
a(P("Do not explain the whole game before you start. Use these short tips when the moment comes. Each one is marked in the scene where it appears."))
a(TBL(["When", "Teach this"],
      [["Scene 1", "How to ask for a check: \"What do you do? Roll d20 and add the number next to the skill.\""],
       ["Scene 2", "A turn: move, take one action, maybe one bonus action. Attack = d20 + the number on the weapon."],
       ["Scene 2", "RP: Reiatsu Points pay for tricks. They come back after a rest."],
       ["Scene 3", "Skills and Insight: some problems are solved by talking, not fighting."],
       ["Level up", "Subclass: the choice that defines your character from level 2."],
       ["Scene 4", "Weak points: if a monster shows a weakness, use it."]], [24, 136]))
a(CALL("Keep It Light", "In the first two scenes, lean toward saying yes and keeping the story moving. A new player who makes a bad roll and still gets to do something fun comes back next week. Fudge nothing, but be generous about describing what failure looks like."))

a(H1("3. Scenes"))
a(H2("Scene 1: The Briefing"))
a(CALL("Quick Notes: Scene 1", "<b>Goal:</b> introduce characters and the job. <b>Where:</b> a quiet street at the edge of the town, 10:40 pm. <b>Key person:</b> Senpai Mori. <b>No rolls needed.</b> <b>Teach:</b> asking for a check once. <b>Ends when:</b> everyone has said one line and they walk to the station."))
a(P("<i>The street is empty. A streetlight buzzes. Senpai Mori is waiting by a vending machine, holding four paper cups of tea. \"Listen,\" she says, \"this is a simple one.\"</i>"))
a(P("Mori explains the job: a train has been seen at Aoba Station at night, but no train has run there in thirty years. People nearby hear a bell. Lost souls have been sighted. The party should find out what is happening, guide any lost souls on and report back. She will wait at the edge of the town. "
    "If they ask, she says it is a Hollow or a lonely ghost, probably both."))
a(P("Let each player introduce their character in one sentence. Then ask each one a simple question: \"What are you carrying that matters to you?\" If they have no idea, give them one. When they ask Mori something clever, reward it with a real answer."))
a(BL(["<b>If a player asks about the bell:</b> it rings at 11:40 every night, and the ringing is slow and sad.",
      "<b>If a player asks for a weapon or tool:</b> Mori hands over a lantern (it lights a 20-foot radius).",
      "<b>Teach a check:</b> \"If you want to read her face, that is an Insight check. Roll a d20 and add your Insight.\" DC 10 reveals she is worried about the Hollow."]))

a(H2("Scene 2: The Platform (Easy)"))
a(CALL("Quick Notes: Scene 2", "<b>Goal:</b> the party's first fight. <b>Foes:</b> 3 Stray Spirits (AC 11, HP 14, +3, 1d6). <b>Difficulty:</b> Easy for four level 1 players. <b>Scale:</b> 2 spirits for 3 players, 4 for 5. <b>Teach:</b> a turn, an attack, RP. <b>Spiritual rule:</b> ignore it in this adventure (your characters' weapons and Kidō are spirit-charged). <b>Ends when:</b> the spirits are down or calmed."))
a(P("<i>The old station is a dark platform with a rusted sign and a clock stopped at 11:40. Cold air drifts along the rails. At the far end three pale figures stand with their backs to you. One of them turns, and its eyes are two pits of black.</i>"))
a(P("<b>Enemies:</b> <b>3 Stray Spirits</b>. They are slow and simple. They attack the nearest living soul. Each Stray Spirit has <b>Touch</b> +3 for 1d6 necrotic, AC 11, HP 14, speed 30. The fight is deliberately easy so that players learn the rules without fear. "
    "If a spirit is reduced to 0 HP, it quietly fades and the player who struck it feels a faint calm, which is the sign that it is released rather than destroyed."))
a(H3("Teach: your first turn"))
a(BL(["<b>On your turn you can move and do one thing.</b> Move up to your speed, then take one action (attack, cast a Kidō, shoot a bow, help a friend).",
      "<b>To attack, roll a d20 and add the number on your weapon.</b> If it beats the enemy's AC, you hit and roll the damage dice.",
      "<b>RP is for tricks.</b> A class feature that says it costs RP spends points from your pool. They return after a short or long rest. Show the first player the RP box on their sheet."]))
a(P("<b>The Platform:</b> benches and pillars give cover (the GM may grant +2 AC). The edge of the platform drops 4 feet to the tracks. A creature that is pushed or falls takes 1d4 and lands prone. Use this once, to show that the world is part of the fight."))
a(CALL("If It Goes Badly", "A Stray Spirit's touch averages 3 damage. A level 1 character has about 11 HP, so nobody should drop on the first round. If a player is at 0 HP, treat them as unconscious and stable (skip the death saves in this scene), and the others have time to finish the fight. Nobody dies in Scene 2."))
a(P("<b>After the fight:</b> the party hears a slow, ringing bell from the old train. The remaining spirits are at the waiting room, calm, looking at them."))

a(H2("Scene 3: The Waiting Room"))
a(CALL("Quick Notes: Scene 3", "<b>Goal:</b> talk, investigate, earn advantages for the final fight. <b>Key person:</b> Mr. Tanabe. <b>Three tasks (all optional):</b> calm the spirits (Persuasion or Performance DC 11), find the watch (Investigation DC 12), read the timetable (Spirit Lore DC 12). <b>Teach:</b> skills and Insight. <b>Ends when:</b> the party tries each task or after 35 minutes."))
a(P("<i>The waiting room is warm and strangely tidy. A dozen pale figures sit on the benches with their coats on their laps. A little old man in a conductor's cap stands up from the ticket desk and bows. \"Good evening. Is it time already?\"</i>"))
a(P("Mr. Tanabe does not know he is dead. Let the players find out gently, through their own questions. He answers honestly, in the fashion of an old man who does not want to be rude. When he learns the truth he is quiet for a moment, then asks for one thing: help finding his watch before the train leaves."))
a(TBL(["Task", "How", "What it gives"],
      [["Calm the spirits", "Persuasion or Performance DC 11. A kind word, a song, a hand held.", "The calm spirits will not join the Fisher in Scene 4. The final fight has two Stray Spirits instead of three."],
       ["Find the watch", "Investigation DC 12 under the ticket desk, or in the old locker.", "Tanabe is moved and rings the conductor's bell in Scene 4: the Fisher loses its next turn (once)."],
       ["Read the timetable", "Spirit Lore DC 12, or Insight DC 12 on Tanabe.", "You learn that the Fisher's mask is weak: attacks against it do double damage (Scene 4: the weak point is known, not hidden)."]], [30, 62, 68]))
a(H3("Teach: skills and Insight"))
a(P("Not every problem is solved with a sword. A skill is something you are good at: Persuasion, Investigation, Spirit Lore. Add the number on your sheet to a d20 and try to beat the DC. Insight reads people. If a player is stuck, a different player can <b>help</b>: give the roller advantage."))
a(P("<b>Ending the scene:</b> the clock above the desk strikes 11:40. The station fills with the sound of a bell. Through the window the party sees a long black train pulling up to the far platform. Tanabe takes off his cap. \"That is my train. Would you mind coming with me?\""))
a(CALL("The Heart of the Scene", "Do not hurry Tanabe. His warmth is why the ending works. When the party says something kind to him, let him answer kindly."))

a(H2("Level Up: Level 2 and Your Subclass"))
a(CALL("Quick Notes: Level Up", "<b>Time:</b> 15 minutes. <b>Everyone becomes level 2</b> (no experience points). <b>Each player:</b> roll or take average HP, pick a subclass, note the new features. <b>Tip:</b> in the creator, set Level to 2 and the subclass picker appears. <b>Rest:</b> the party also takes a short rest (half RP back, Hit Dice for HP)."))
a(P("Take a break at the waiting room's benches. Tell the players: \"You have been through something. You feel stronger.\" Everyone is level 2. This is the first time they choose their <b>subclass</b>, the character's identity: Yamamoto, Aizen, Zaraki, Urahara for Soul Reapers; Uryū, Askin, Haschwalth, Bazz-B for Quincy; Shinji, Grimmjow, Yammy, Ulquiorra for Hollowborn; Ginjō, Riruka, Tsukishima, Orihime for Fullbringer."))
a(BL(["<b>Use the creator.</b> Open it, set Level to 2 and press <b>Level up</b> to see what you get. Read the one-line description of each subclass aloud.",
      "<b>Soul Reapers</b> may swap one Kidō they know. Everyone adds their new HP and gets their new features.",
      "<b>Give a short rest:</b> a short rest takes an hour and gives back half the maximum RP, and players may spend Hit Dice to heal. This is a good time to explain what a rest is.",
      "<b>Make it a moment.</b> Ask each player: \"What does your character do the first time they use this?\" Let them describe it."]))

a(H2("Scene 4: The Last Train (Medium)"))
a(CALL("Quick Notes: Scene 4", "<b>Goal:</b> defeat or drive off the Fisher. <b>Foes:</b> Fisher Hollow (AC 13, HP 55) + 2 Stray Spirits (or 1 if the spirits were calmed). <b>Weak point:</b> its mask, AC 10, double damage. <b>Bait:</b> each round it pulls one PC 15 ft (Wis DC 12). <b>Watch:</b> if found, the bell stuns the Fisher once. <b>Scale:</b> 3 players: Fisher HP 40. <b>If it goes badly:</b> Tanabe stands in front of a PC."))
a(P("<i>The train is long and black, with warm yellow windows. The carriage doors stand open. At the end of the platform a hunched shape in a conductor's coat hangs from the roof by a long, thin line. It rings a bell, and every spirit on the platform turns toward the sound.</i>"))
a(P("<b>Enemies:</b> the <b>Fisher Hollow</b> (elite) and <b>two Stray Spirits</b> (one if the spirits were calmed in Scene 3). That is 4 Threat Points, a Medium fight for four level 2 players."))
a(BL(["<b>Lure:</b> at the start of its turn the Fisher uses Spirit Bait on one player (Wisdom DC 12, or they must move 15 feet toward it). The Lure Tendril then pulls a hit target 15 feet. It tries to separate the weakest player.",
      "<b>Weak point:</b> the mask has AC 10, and a hit on it deals double damage. Players who read the timetable know this. Otherwise, a DC 12 Insight or Perception check on the second round reveals it.",
      "<b>The watch:</b> if the party found it, Tanabe rings the conductor's bell once during the fight (use it any time): the Fisher loses its next turn and drops its tendril.",
      "<b>Tanabe helps:</b> he cannot fight, but he stands in the doorway and calls \"Please step away from the doors!\" Once, he can block a Lure (the target is not pulled)."]))
a(H3("Teach: use the weakness"))
a(P("If a monster has a weak spot, target it. The mask has AC 10, which is easier to hit than the body (AC 13), and a hit does double damage. Players who aim for it will end the fight in half the time."))
a(CALL("Tuning", "If the fight drags past 6 rounds, the Fisher panics and flees to the roof. The party gets a final chance to strike. If two or more PCs are unconscious, Tanabe steps in and shields one of them (they cannot be hit until the start of their next turn)."))

a(H2("Scene 5: The Last Stop"))
a(CALL("Quick Notes: Scene 5", "<b>Goal:</b> a quiet ending. <b>Tanabe moves on.</b> <b>Reward:</b> one uncommon relic for the party. <b>Hook:</b> a lantern in the Fisher's coat. <b>Time:</b> 15 minutes."))
a(P("<i>The Fisher is gone. The train is quiet. Tanabe stands on the platform with his watch in his hand, and for the first time in thirty years it is ticking. \"Thank you,\" he says. \"I think I can go home now.\"</i>"))
a(BL(["<b>Konso:</b> a Soul Reaper (or any player who describes it) can guide Tanabe and the other spirits on. It takes no roll. Ask the player how they do it.",
      "<b>Reward:</b> Mori meets the party. The party finds <b>one uncommon relic</b> in the conductor's locker (suggest a Spirit-Thread Cloak: +1 AC). Everyone stays level 2.",
      "<b>The hook:</b> in the Fisher's coat is a paper lantern with a name written on it, and a river you have not seen. Mori says the town of Kurenai has a lantern festival coming. <i>The Lantern Night</i> begins here."]))
a(CALL("What to Do Next", "Run one or two short sessions of your own, or the level 3 one-shot in the Game Master's Guide (<i>The Night the Gate Opened</i>), to reach levels 3 and 4. Then play <i>The Lantern Night</i> at level 5."))

a(PB())
a(H1("4. Running the Adventure"))
a(H2("Scaling"))
a(TBL(["Players", "Scene 2", "Scene 4"],
      [["3", "2 Stray Spirits", "Fisher Hollow with 40 HP, 1 Stray Spirit"],
       ["4", "3 Stray Spirits", "Fisher Hollow (55 HP) and 2 Stray Spirits"],
       ["5", "4 Stray Spirits", "Fisher Hollow (55 HP) and 3 Stray Spirits"]], [24, 54, 82]))
a(H2("Tips for the Game Master"))
a(BL(["Read the room. If the table is having fun with Tanabe, give them more time. If they are restless, move to the fight.",
      "Say what happened, not just numbers. \"You hit. It staggers back and its mask cracks\" beats \"You hit for 6.\"",
      "Give every player a spotlight moment in each scene: a question to answer, a check to make, a choice to describe.",
      "Do not kill a first-time character in scene 2. If someone drops, they are out for the fight but not dead. From scene 3 on, use the normal death-save rules.",
      "If a rule is unclear, make a quick ruling and keep going. You can look it up after the session."]))
a(CALL("Next Steps for the Table", "After the session ask each player: what was your favourite moment, and what do you want your character to do next? Write the answers down. They are your next adventure."))

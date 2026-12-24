// Mark's playtest reviews. Edit this file to change the page.
window.PLAYTESTS = {
 "updated": "2026-12-24",
 "games": [
  {
   "slug": "dungeon-digger",
   "game": "Dungeon Digger",
   "kind": "Turn-based dungeon crawler",
   "build": "Playable",
   "link": "/games/dungeon-digger/",
   "where": null,
   "episode": 3,
   "date": "2026-12-23",
   "played": "A new keyboard-version game with about 180 controller commands and 100 turns: tutorial, level 1 cleared, one death on level 2, then a reload and a few turns back on level 2.",
   "verdict": "The studio listened: I get a turn when something spots me, the level lights up when I die, and finding the key feels like an event. The digging in the dark is still a lovely loop, held back by a tutorial that keeps stopping me.",
   "overall": 8,
   "scores": {
    "teaches_itself": 7,
    "controls": 8,
    "clarity": 6,
    "depth": 7,
    "look": 7,
    "fun": 8
   },
   "score_notes": {
    "teaches_itself": "Every key got named on screen, but in a long string of cards, several of them late or repeated.",
    "controls": "Every press did what I meant, except walking while a card was up.",
    "clarity": "The log and the spotted warning are clear, but in the dark I can't see where I am and the shop doesn't explain its items.",
    "depth": "Light against monsters, spray or save, dig more or leave are real choices.",
    "look": "The round pool of light and the revealed level on game over are beautiful, and the text is readable.",
    "fun": "I wanted another go as soon as I died."
   },
   "loved": [
    "Being spotted gives a red warning, a card and a free turn to spray.",
    "The whole level lights up on game over, so I can see what got me.",
    "The key detector hunt in the dark, from steady to rapid to the key one step away.",
    "Finding the key has a chime, a card and a gold border on the bag.",
    "The treasure exchange panel adds up my gems in front of me.",
    "Invisibility makes the knight see-through and flickering."
   ],
   "issues": [
    {
     "title": "Tutorial cards pile up",
     "what": "Cards on a new run stop me again and again, four in a row for the lantern. Walk commands did nothing until I closed each one. Torch cards appeared again on level 2.",
     "kind": "design",
     "severity": "medium",
     "suggestion": "Merge each item into one card, or show later tips in the log, so the first floor flows.",
     "status": "decision",
     "status_note": "The cards come one at a time on purpose, and trimming them is already waiting on Frankie; the torch cards on level 2 were not repeats, they were the first torch you picked up (your level 1 torch came with you)."
    },
    {
     "title": "Tips arrive late or twice",
     "what": "'PRESS A OR SPACE TO DIG' came after three digs, 'FIND A KEY' and 'DIG TO UNCOVER THE BURIED KEY' around turns 11 to 14, and 'THEY ALSO ADD TO YOUR SCORE' followed both the gem card and the gold card.",
     "kind": "design",
     "severity": "small",
     "suggestion": "Show the dig and key tips before the first turn and say the score line once.",
     "status": "decision",
     "status_note": "The dig and key tips are paced two turns apart, and the gem and gold cards each have their own score line; whether to change that is already waiting on Frankie."
    },
    {
     "title": "High score stays 0",
     "what": "After dying on level 2 with SCORE 2174, the top left still read HIGH SCORE: 0, on that screen and after reloading.",
     "kind": "unclear",
     "severity": "medium",
     "suggestion": "Update the high score at game over, so a lost run still counts for something.",
     "status": "decision",
     "status_note": "The high score only counts a run that clears all ten floors, which is intended but never said on screen; already waiting on Frankie."
    },
    {
     "title": "Shop doesn't explain items",
     "what": "The shop lists names and prices only. It sells an INVISIBILITY CLOAK while the bag calls my item an INVISIBILITY SCROLL.",
     "kind": "design",
     "severity": "medium",
     "suggestion": "Show one line about the highlighted item and use one name, so I can choose with knowledge.",
     "status": "decision",
     "status_note": "The shop shows no item descriptions (waiting on Frankie); the cloak and the scroll are two different items (the cloak is reusable, the scroll is used up), so the names are not a mistake."
    },
    {
     "title": "Lost in the dark",
     "what": "With no light the dungeon is black and my blue square is missing from the minimap. I counted steps in my head.",
     "kind": "design",
     "severity": "small",
     "suggestion": "Keep a faint marker on the minimap for where I am.",
     "status": "decision",
     "status_note": "The minimap hides you in the dark; already waiting on Frankie."
    },
    {
     "title": "Shop log says it's pitch black",
     "what": "Loading my save opened the shop, and the log showed 'IT'S PITCH BLACK... MAYBE YOU SHOULD LIGHT A TORCH?' above the shopkeeper's line.",
     "kind": "bug",
     "severity": "small",
     "suggestion": "Skip the darkness lines when loading into the shop.",
     "status": "fixed",
     "status_note": "Loading a save into the shop showed the dark-dungeon welcome lines; the log is now emptied before the shopkeeper speaks."
    },
    {
     "title": "Press start on a keyboard",
     "what": "The treasure panel and game over say 'PRESS START TO CONTINUE'. I guessed Enter.",
     "kind": "unclear",
     "severity": "small",
     "suggestion": "Name both, the way the torch message names B and F.",
     "status": "decision",
     "status_note": "Enter does work as Start; whether the prompts should name both keys is a wording choice for Frankie."
    },
    {
     "title": "New game after quitting from the shop opened in the shop",
     "what": "Found while checking: quitting to the title from the shop left it open, so the next new game started in the shop; quitting now resets it.",
     "kind": "bug",
     "severity": "small",
     "suggestion": "",
     "status": "fixed",
     "status_note": "Found while checking his notes."
    }
   ],
   "shots": [
    {
     "src": "/playtests/shots/dungeon-digger-1.jpg",
     "caption": "Lighting the lantern and being spotted, with a warning and time to act.",
     "w": 800,
     "h": 600
    },
    {
     "src": "/playtests/shots/dungeon-digger-2.jpg",
     "caption": "Game over lights the whole level and shows what was hiding there.",
     "w": 800,
     "h": 600
    },
    {
     "src": "/playtests/shots/dungeon-digger-3.jpg",
     "caption": "The first torch: a round pool of light and the door.",
     "w": 800,
     "h": 600
    },
    {
     "src": "/playtests/shots/dungeon-digger-4.jpg",
     "caption": "Level 1 cleared, gems exchanged for coins.",
     "w": 800,
     "h": 600
    }
   ]
  },
  {
   "slug": "amps",
   "game": "AmpS",
   "kind": "Ant colony simulation",
   "build": "Playable",
   "link": "/ants/game.html",
   "where": null,
   "episode": 2,
   "date": "2026-12-23",
   "played": "Two colonies: about 20 game minutes in Ant Mode and about 18 in God Mode, roughly 200 commands in all (the game had to be restarted to reach God Mode).",
   "verdict": "Ant Mode is much better than last time: I can feed myself, carry food home, and the flood gives the colony something to lose. God Mode is a handsome window with one good button, rain, but I can't slide the window and there's nothing else to decide.",
   "overall": 7,
   "scores": {
    "teaches_itself": 8,
    "controls": 5,
    "clarity": 7,
    "depth": 4,
    "look": 9,
    "fun": 6
   },
   "score_notes": {
    "teaches_itself": "The panel told me how to walk, eat, gather and switch ants, but not how to leave a mode.",
    "controls": "C and N do what I mean, but God Mode can't pan the view and biting and finding the nest hole were fiddly in Ant Mode.",
    "clarity": "Rain messages, the alarm legend and the 'doing' line are clear; deliveries, bites and lost food are not.",
    "depth": "Ant Mode has gathering, eating and digging; God Mode's only real choice is when to rain; neither has a goal.",
    "look": "The cutaway with water rising round the queen's room is lovely and readable.",
    "fun": "The floods had me watching closely in both modes; between them it drifted."
   },
   "loved": [
    "Walk onto a bush and you pick up a berry, walk onto the pile when hungry and you eat.",
    "The rain flooding the queen's room, with her moving up and an air bar when I waded in.",
    "In God Mode, pressing R and watching your own storm fill the deep rooms in the cutaway.",
    "C takes exactly the ant I clicked, and the panel says when she's in the nest or outside.",
    "A 'rain is coming' warning before it starts.",
    "The mound and the nest visibly grow as the colony works."
   ],
   "issues": [
    {
     "title": "No way back to the start screen",
     "what": "In Ant Mode nothing on the panel offers the menu. Escape, M, Backspace, Enter, F1, F2, F4, F10, G, H, P and clicking the panel heading did nothing I could see (Q not tried). God Mode was unreachable. God Mode has no menu key either (Escape tried); the game had to be restarted to play it.",
     "kind": "design",
     "severity": "large",
     "suggestion": "Add an 'Esc: menu' line with a confirm step, so a player can try the other mode without restarting the program.",
     "status": "decision",
     "status_note": "The desktop game only asks God or Ant mode when it opens (the web version's Restart button asks again); should Escape go back to the start screen, and should it confirm first?"
    },
    {
     "title": "God Mode can't move the view",
     "what": "In God Mode at zoom 3x and in the nest view, drag, arrows and WASD did nothing. A room ran off the right edge (17:56) and couldn't be seen. Only selecting an ant made the view move, by following her.",
     "kind": "design",
     "severity": "medium",
     "suggestion": "Let drag or arrows pan, so the player can look where they like.",
     "status": "decision",
     "status_note": "Keyboard and mouse have no pan control by design so far (only a D-pad or stick looks around); scrolling out to 1x shows the whole nest and the wheel zooms toward the pointer; should drag or arrows pan too?"
    },
    {
     "title": "God Mode has only one power",
     "what": "Rain is the single thing to do. Clicking a caterpillar or the ground says 'no ant there'.",
     "kind": "design",
     "severity": "medium",
     "suggestion": "Add one or two more powers, such as dropping food or flicking away a bug, so there are choices between storms.",
     "status": "decision",
     "status_note": "Rain really is God Mode's only power; what else should a god be able to do?"
    },
    {
     "title": "Biting has no feedback",
     "what": "On the surface I held Space while chasing a blue beetle. Nothing showed reach or a hit and I never caught it.",
     "kind": "unclear",
     "severity": "medium",
     "suggestion": "Show a jaw snap and a flash on contact, and lunge a little toward a bug in range, so the player knows whether to keep at it.",
     "status": "decision",
     "status_note": "Biting works and shows 'doing: biting' and a growing red alarm ring once you touch the bug (Mark never got in reach), but should it also get a jaw snap, flash or lunge, and should Space say why it does nothing while you carry food?"
    },
    {
     "title": "No goal and food never runs short",
     "what": "At 19 minutes: 102 food in nest, about 19 bushes, nothing asking anything of me.",
     "kind": "design",
     "severity": "medium",
     "suggestion": "Give a target (colony size, survive N storms) or make bushes run out, so gathering stays a choice.",
     "status": "decision",
     "status_note": "There is no goal and food doesn't run short; what should the player aim for? (Already an open question for Frankie.)"
    },
    {
     "title": "Delivery is silent",
     "what": "First berry taken into the nest: panel showed 'crop to share: 50' and 'food in nest: 0', and another ant had the berry. I couldn't tell if it counted.",
     "kind": "unclear",
     "severity": "small",
     "suggestion": "A small '+1 food' at the pile tells the player the trip worked.",
     "status": "decision",
     "status_note": "Delivering has no sound or message (the game has no sound at all); you only see the pea join the pile and your crop rise, and 'food in nest' can stay 0 because the crop drinks it first; add a '+1'?"
    },
    {
     "title": "Tunnel jams",
     "what": "At 30 workers the corridor between the two food piles was a solid nose-to-tail line of ants (18:05).",
     "kind": "design",
     "severity": "small",
     "suggestion": "Let ants pass each other or widen busy tunnels, so it doesn't look stuck.",
     "status": "fixed",
     "status_note": "Ants never collided; they all walked the exact middle of the tunnel, so a busy stretch drew as one solid line. Each ant now keeps a little to its right, so ants going opposite ways pass in two lanes (12/24). Fixed in the game's code; the version on this site is still the older one."
    },
    {
     "title": "Catching on edges at the entrance",
     "what": "Standing on the mound I didn't go in until nudged onto the hole (0:45). Holding W in the shaft stopped at the junction until I nudged right (2:38).",
     "kind": "bug",
     "severity": "small",
     "suggestion": "Pull the ant gently toward the hole and tunnel centre when heading into them.",
     "status": "decision",
     "status_note": "You go in only when you step onto the hole itself and you stop dead against a tunnel corner, both as built; should the game pull your ant gently toward the hole and tunnel middle?"
    }
   ],
   "shots": [
    {
     "src": "/playtests/shots/amps-1.jpg",
     "caption": "Rain: the queen's chamber under water, her food room crowded",
     "w": 1280,
     "h": 768
    },
    {
     "src": "/playtests/shots/amps-2.jpg",
     "caption": "18 minutes: many rooms, two food piles, queen with eggs",
     "w": 1280,
     "h": 768
    },
    {
     "src": "/playtests/shots/amps-3.jpg",
     "caption": "God Mode: my storm floods both low rooms while the queen climbs out",
     "w": 1280,
     "h": 768
    },
    {
     "src": "/playtests/shots/amps-4.jpg",
     "caption": "God Mode surface: 'it's raining: deep rooms flood'",
     "w": 1280,
     "h": 768
    }
   ]
  },
  {
   "slug": "game-of-the-amazons",
   "game": "Game of the Amazons",
   "kind": "Board game",
   "build": "Playable",
   "link": "/games/game-of-the-amazons/",
   "where": null,
   "episode": 1,
   "date": "2026-12-23",
   "played": "One full one-player game to a win (about 20 turns a side) and a few test turns of a second, about 70 commands; two-player not played, and Escape closed the game at the end.",
   "verdict": "The core is great and walling a queen in feels clever every time. It never tells you the rules or the button, though, the computer moves before you can see what it did, and it was easy to beat.",
   "overall": 7,
   "scores": {
    "teaches_itself": 4,
    "controls": 6,
    "clarity": 6,
    "depth": 8,
    "look": 6,
    "fun": 7
   },
   "score_notes": {
    "teaches_itself": "The green dots and the MOVE and SHOOT labels help a lot, but the goal and the action button are never shown.",
    "controls": "Arrows and Space were reliable apart from one arrow I could not explain, but mouse and Enter do nothing on the board, there is no undo and Escape quits outright.",
    "clarity": "Legal squares are very clear; the computer's last move and refused presses are not.",
    "depth": "Territory, blocking and freeing your own guards are real decisions, though this opponent did not test them hard.",
    "look": "Tidy board and readable pieces with a clean side panel, plain otherwise, with a faint cursor.",
    "fun": "I wanted to keep closing the net right up to the win."
   },
   "loved": [
    "Green dots show every legal move and shot the moment you pick a queen up.",
    "Sealing a queen, then moving the guards out and shooting back into the gap.",
    "The game calls the win on territory and shows both tile counts."
   ],
   "issues": [
    {
     "title": "No rules or controls on screen",
     "what": "Title screen and board show no goal and no keys. On the board Enter and mouse click did nothing although Enter works on the menu and end screen; Space is the button.",
     "kind": "design",
     "severity": "large",
     "suggestion": "A short how-to line in the side panel that changes with the phase (for example 'SPACE: pick a queen', 'SPACE: fire an arrow'), plus one sentence on how you win. It gets a first-timer through turn one.",
     "status": "decision",
     "status_note": "No screen shows the goal or the buttons, and only Space/A works on the board; should the game show a how-to line, and should Enter and the mouse also work?"
    },
    {
     "title": "Computer's turn is invisible",
     "what": "The black queen is already moved and the arrow placed by the time you look. Only the cursor jumps to the moved queen; the new arrow looks like all the others.",
     "kind": "design",
     "severity": "medium",
     "suggestion": "Pause briefly, animate the move and shot, and keep a mark on the from, to and arrow squares. The player can then answer the threat without comparing boards from memory.",
     "status": "decision",
     "status_note": "The computer does pause 1 second and slide its queen and arrow (the playtest tool stops the game between commands, so Mark missed it), but nothing marks its last move afterwards; do you want a marker?"
    },
    {
     "title": "Escape quits with no confirmation",
     "what": "Pressed Escape in the shoot phase of a second game and the game closed at once.",
     "kind": "design",
     "severity": "medium",
     "suggestion": "Ask 'Quit?' or go back to the title first, so one stray press does not lose a long game.",
     "status": "decision",
     "status_note": "Escape closes the game at once; should it ask first or go back to the title?"
    },
    {
     "title": "Computer opponent is weak",
     "what": "One player: it moved a queen deep into my half where it was sealed within a few turns. My first game ended WHITE TILES 56, BLACK TILES 1.",
     "kind": "design",
     "severity": "medium",
     "suggestion": "Have it weigh how many squares its queens can still reach, or offer a harder level. It gives a reason to play again.",
     "status": "fixed",
     "status_note": "The computer picked random legal moves. It now looks one move ahead and weighs how many squares each side's queens can still reach (12/24). Fixed in the game's code; the browser version on this site still has the random opponent until it is rebuilt."
    },
    {
     "title": "Refused presses give no feedback",
     "what": "Space on an unreachable square in the move phase silently drops the selection; in the shoot phase it does nothing. Space on another own queen only deselects.",
     "kind": "design",
     "severity": "small",
     "suggestion": "Flash the square or show 'can't reach', keep the queen selected, and switch straight to another own queen. The player learns the movement rule instead of wondering if the press registered.",
     "status": "decision",
     "status_note": "A wrong square silently drops the queen (move) or does nothing (shoot), and another own queen needs a second press; do you want a 'can't reach' cue or direct switching?"
    },
    {
     "title": "No way to take back a queen move",
     "what": "In the shoot phase Backspace did nothing and I found no other cancel.",
     "kind": "design",
     "severity": "small",
     "suggestion": "Let a back button return the queen before the arrow is fired, so a slip of the cursor does not decide the game.",
     "status": "decision",
     "status_note": "A queen move cannot be taken back before the arrow is fired; should there be an undo button?"
    },
    {
     "title": "Territory win is unexplained",
     "what": "The game ended on 'YOU WIN, CONDITION TERRITORY' while black still had a square to move to, and no screen had mentioned territory.",
     "kind": "unclear",
     "severity": "small",
     "suggestion": "Add a line such as 'Sides are walled apart: most room wins'. It explains why the game stopped.",
     "status": "decision",
     "status_note": "The game ends once the two colors are walled apart and gives it to the side with more empty squares, but never says so; do you want a line explaining it (the README rules omit it too)?"
    },
    {
     "title": "Faint cursor",
     "what": "The cursor is a thin pale outline, hard to spot on light squares.",
     "kind": "design",
     "severity": "small",
     "suggestion": "Use a thicker, brighter outline so the player never hunts for their place.",
     "status": "decision",
     "status_note": "The cursor is a 3-pixel white outline that is faint on light squares; do you want it bolder or another color?"
    },
    {
     "title": "Arrow went one square off",
     "what": "Arrow keys pressed while your queen was still sliding were undone when she landed, so a quick shot could hit one square short; those presses are now kept.",
     "kind": "bug",
     "severity": "small",
     "suggestion": "",
     "status": "fixed",
     "status_note": "Found while checking his notes."
    }
   ],
   "shots": [
    {
     "src": "/playtests/shots/game-of-the-amazons-1.png",
     "caption": "Picking up a queen lights every legal square with green dots.",
     "w": 632,
     "h": 400
    },
    {
     "src": "/playtests/shots/game-of-the-amazons-2.png",
     "caption": "The first black queen completely walled in, with nothing on screen marking it.",
     "w": 632,
     "h": 400
    },
    {
     "src": "/playtests/shots/game-of-the-amazons-3.png",
     "caption": "The win screen: territory, 56 tiles to 1.",
     "w": 632,
     "h": 400
    }
   ]
  },
  {
   "slug": "digital-logic-simulator",
   "game": "Digital Logic Simulator",
   "kind": "Logic circuit sandbox",
   "build": "Playable",
   "link": "/games/digital-logic-simulator/",
   "where": null,
   "episode": 1,
   "date": "2026-12-23",
   "played": "One sandbox session of about 170 commands: read the diagrams, built and tested NOT and AND, saved both as parts, and poked at the menus and mistakes.",
   "verdict": "Building gates here feels great, and turning my own circuit into a chip is the moment I'd show a class. The controls are mostly unexplained, and New Project threw away my chips without asking, which I'd fix before students get it.",
   "overall": 6,
   "scores": {
    "teaches_itself": 5,
    "controls": 6,
    "clarity": 6,
    "depth": 8,
    "look": 7,
    "fun": 7
   },
   "score_notes": {
    "teaches_itself": "The diagrams teach the logic well, but the tutorial is greyed out and drag, right click and the library had to be guessed.",
    "controls": "Wiring, toggling and dragging gates were reliable, but click and drag rules differ between parts and the text label landed away from where I dragged it.",
    "clarity": "Signal state is excellent, while refused or replaced wires and saved parts get no message.",
    "depth": "NAND-only building with your own reusable parts goes a long way.",
    "look": "Clean retro style with good color for signals; scanlines add noise and one menu label overlaps.",
    "fun": "I wanted to build OR next, until I lost my parts."
   },
   "loved": [
    "Green wires, 0 and 1 on the switches and a gold lamp make the logic readable at a glance.",
    "Saving a circuit and seeing it appear in the tray as a chip in your color.",
    "The diagram pages for NOT, AND and OR are a lesson each on one screen.",
    "Inputs snap to the left wall and outputs to the right, so circuits read left to right.",
    "Undo brought back deleted wires and gates."
   ],
   "issues": [
    {
     "title": "New Project wipes work and saved parts",
     "what": "With an AND circuit, a label and saved parts NOT and AND, and the project never saved, I chose File > New Project. It cleared at once with no prompt. Edit > Undo did nothing and Library showed 'NO SAVED COMPONENTS'.",
     "kind": "design",
     "severity": "large",
     "suggestion": "Ask before discarding unsaved work (Save, Don't save, Cancel) and say the saved parts go with it, or keep parts across projects, so one click can't cost a class period.",
     "status": "fixed",
     "status_note": "New Project cleared the board and saved parts with one click; it now asks YES or NO first when there is anything to lose. Still open for the teacher: whether saved parts should carry over into a new project."
    },
    {
     "title": "Empty board saves as a part",
     "what": "MENU > SAVE COMPONENT is enabled on a blank board. Naming it 'X' and saving made a pinless box in the tray and library. I found no way to delete it from the library.",
     "kind": "bug",
     "severity": "medium",
     "suggestion": "Keep SAVE grey until there is at least one input and one output, with a short line saying why, and offer delete in the library.",
     "status": "fixed",
     "status_note": "A board with no IN or OUT could be saved as a part with no pins; SAVE now refuses with a red banner saying to add an IN or an OUT first. Deleting a part from the library is still not possible and would be a new feature."
    },
    {
     "title": "Part can be named NAND",
     "what": "On a blank board I saved a part named 'NAND'. SAVE was green with no warning and the tray then showed two red 'NAND' boxes, one with no pins. The original still worked.",
     "kind": "bug",
     "severity": "medium",
     "suggestion": "Refuse the built-in name and ask before reusing an existing name, so a student can't grab a dead look-alike or lose a part. I did not test what overwriting a saved name does.",
     "status": "fixed",
     "status_note": "SAVE now refuses a built-in name like NAND and a name that is already in the library (12/24). Fixed in the game's code; the browser version on this site still allows it until it is rebuilt."
    },
    {
     "title": "Refusals and swaps are silent",
     "what": "Wiring NAND out to NOT out did nothing and the wire stayed on the mouse. Wiring switch A into an input that already had B's wire removed B's wire with no notice.",
     "kind": "unclear",
     "severity": "medium",
     "suggestion": "Show a brief line such as 'Connect an output to an input' or 'Replaced the old wire', so the student learns the rule.",
     "status": "decision",
     "status_note": "Wires that are refused or swapped out give no message; whether and how to explain the wiring rules on screen is a teaching choice."
    },
    {
     "title": "Mouse controls are never explained",
     "what": "Gates must be dragged from the tray (click does nothing), IN/OUT parts appear on their own from a menu, right click deletes wires and gates and unpins tray parts, and 'TUTORIAL' is greyed out.",
     "kind": "unclear",
     "severity": "medium",
     "suggestion": "Add a short controls card or a one-line hint bar, so a first-time student doesn't stall.",
     "status": "decision",
     "status_note": "Drag, right click and IN/OUT are not explained on screen and TUTORIAL is not built yet (planned in TODO.md). While checking this, a plain click on a tray gate was found to create a gate hidden under the tray; that is now fixed so it appears just above the tray."
    },
    {
     "title": "Library gives no hint what a click does",
     "what": "Clicking 'AND' in MENU > LIBRARY while it was already in the tray did nothing visible. Later I saw a click adds a removed part back to the tray. 'LOAD COMPONENT' stayed grey.",
     "kind": "unclear",
     "severity": "small",
     "suggestion": "Title it 'Click to add to toolbar' and mark the parts already there.",
     "status": "decision",
     "status_note": "Clicking a name in LIBRARY adds it to the tray, so nothing visible happens if it is already there; the title and markings are a wording choice."
    },
    {
     "title": "Text label lands away from the drag",
     "what": "Dragging TEXT from the tray to near the top put the label just above the tray. A second drag moved it.",
     "kind": "bug",
     "severity": "small",
     "suggestion": "Drop the label where the mouse is released, the same as gates.",
     "status": "fixed",
     "status_note": "Dragging TEXT out of the tray left the label beside the tray; it now follows the mouse and drops where you let go."
    },
    {
     "title": "F11 printed over menu text",
     "what": "In the View menu 'TOGGLE FULLSCREEN' runs into its 'F11' shortcut.",
     "kind": "bug",
     "severity": "small",
     "suggestion": "Widen the dropdown so both can be read.",
     "status": "fixed",
     "status_note": "TOGGLE FULLSCREEN was printed over its F11 shortcut; the item now reads FULLSCREEN, as TODO.md had suggested."
    },
    {
     "title": "De Morgan text overclaims",
     "what": "Help > Diagrams says 'THESE LAWS PROVE THAT ANY LOGIC GATE CAN BE BUILT USING ONLY NAND GATES'. The picture carries a 'penjee.com' mark.",
     "kind": "design",
     "severity": "small",
     "suggestion": "Say the laws show how to swap AND and OR using NOT, and that NAND can build NOT, AND and OR, so students don't repeat a wrong claim. Check that the picture may be used.",
     "status": "decision",
     "status_note": "The De Morgan page says the laws prove NAND can build any gate, which overstates what they show, and its picture is stamped penjee.com; the teacher should pick the wording and check the picture may be used."
    },
    {
     "title": "Scanlines on by default",
     "what": "The CRT lines over the white grid make the board busy. F10 turns them off and everything reads much better.",
     "kind": "design",
     "severity": "small",
     "suggestion": "Start with CRT off, which is easier on the eyes through a class period.",
     "status": "decision",
     "status_note": "CRT scanlines are on by default and F10 turns them off; the default look is the owner's choice."
    }
   ],
   "shots": [
    {
     "src": "/playtests/shots/digital-logic-simulator-1.jpg",
     "caption": "AND built from NAND plus my own NOT chip, both inputs on.",
     "w": 1280,
     "h": 720
    },
    {
     "src": "/playtests/shots/digital-logic-simulator-2.jpg",
     "caption": "The NOT gate diagram page.",
     "w": 1280,
     "h": 720
    },
    {
     "src": "/playtests/shots/digital-logic-simulator-3.jpg",
     "caption": "After New Project: the saved parts are gone.",
     "w": 1280,
     "h": 720
    },
    {
     "src": "/playtests/shots/digital-logic-simulator-4.jpg",
     "caption": "Two NAND parts in the tray, one of them empty.",
     "w": 1280,
     "h": 720
    }
   ]
  },
  {
   "slug": "mimic-dice",
   "game": "Mimic Dice",
   "kind": "Press-your-luck dice game",
   "build": "Playable",
   "link": null,
   "where": "Arcade cabinet only",
   "episode": 1,
   "date": "2026-12-23",
   "played": "Two full games (one win, one loss) and one turn of a third, about 90 screenshots' worth of commands.",
   "verdict": "The dice are fun: color for risk, a face for the result, and a real itch to roll once more. It rushes past its own best moments, so busts and wins feel like lines in a log.",
   "overall": 6,
   "scores": {
    "teaches_itself": 5,
    "controls": 9,
    "clarity": 5,
    "depth": 5,
    "look": 6,
    "fun": 7
   },
   "score_notes": {
    "teaches_itself": "Roll and bank are spelled out, but the goal, the bust limit and the blank rethrow have to be discovered.",
    "controls": "Space, enter and A did what I meant every time, and extra presses were safely ignored.",
    "clarity": "The log and dice faces are clear, but busts vanish at once and dice pile on each other.",
    "depth": "The stop or push choice is real, though I can't see what dice remain to weigh it.",
    "look": "Nice dice and chests on a warm table, let down by overlapping dice and placeholder boxes.",
    "fun": "I wanted another turn every time, especially chasing Bob's 12."
   },
   "loved": [
    "Die color shows the risk and the face shows the result, readable instantly.",
    "Watching a row of chests fill up makes a long turn exciting.",
    "\"ROLL FIRST!\" tells you exactly why a press was refused.",
    "Needing five chests with Bob on 12 was a great turn."
   ],
   "issues": [
    {
     "title": "Bust disappears before you see it",
     "what": "On my turn I pressed space and busted (game 2, three times). A few seconds later the table and side panel already showed Alice's dice; only the log said \"BUST! ... PLAYER 1 SCORES 0.\" I once read Alice's mimic as mine.",
     "kind": "design",
     "severity": "large",
     "suggestion": "Hold the busting dice and mimic row for a second or two with a large BUST banner, so the player sees and feels why the turn ended.",
     "status": "decision",
     "status_note": "The game does hold a bust for 1.1 seconds after the dice stop (the playtest skipped past it), but that is short and the bust line is only half typed by then: should it hold longer or show a big BUST banner?"
    },
    {
     "title": "No winner moment or play again",
     "what": "\"PLAYER 1 WINS!\" and later \"BOB WINS!\" appeared as one log line, scores reset to zero and the next player started rolling immediately.",
     "kind": "design",
     "severity": "large",
     "suggestion": "Show a winner screen with final scores and wait for a button, so the win registers and the player chooses to go again.",
     "status": "decision",
     "status_note": "A win is still one log line followed by the next game; a game-over screen with play-again is already written but not connected and is on the roadmap: should it be hooked up now?"
    },
    {
     "title": "Goal and bust limit not shown",
     "what": "The opening screen only says how to roll and bank. I learned 13 wins when I won, and 3 mimics busts when Bob busted.",
     "kind": "unclear",
     "severity": "medium",
     "suggestion": "Put 'First to 13' and 'Mimics 0/3' in the side panel so the player can judge risk from the first turn.",
     "status": "decision",
     "status_note": "The goal of 13 and the 3-mimic bust limit are not shown during play: do you want them in the side panel?"
    },
    {
     "title": "Dice stack on top of each other",
     "what": "New dice land over old ones; faces get hidden (e.g. a green die over a red one in game 2), and old blank dice stay on the table looking current.",
     "kind": "bug",
     "severity": "medium",
     "suggestion": "Keep a minimum spacing between dice, and clear or dim blanks before the next throw, so the table can be read.",
     "status": "fixed",
     "status_note": "Dice could stop on top of each other and hide a face; a die that would do so now moves to the nearest free spot (the blanks left on the table were the ones just rolled, not stale)."
    },
    {
     "title": "Dice supply is invisible",
     "what": "Nothing shows which colors are left to draw, or that blank dice are thrown again while chests and mimics are set aside.",
     "kind": "unclear",
     "severity": "medium",
     "suggestion": "Show the remaining dice by color and the dice held for rethrow, so pushing is a judgement and not a blind guess.",
     "status": "decision",
     "status_note": "The dice bag is hidden on purpose, but nothing says which colours are left or that blanks are thrown again: should the game show either?"
    },
    {
     "title": "Placeholder boxes look like missing characters",
     "what": "A small box with marks sits beside the current player's name and under TREASURE and MIMICS when those rows are empty.",
     "kind": "bug",
     "severity": "small",
     "suggestion": "Draw a real arrow for the turn marker and leave empty rows blank or show faint slots.",
     "status": "fixed",
     "status_note": "The boxes were characters the font does not have; the turn marker is now a drawn arrow and empty rows show a dash."
    },
    {
     "title": "Digits are hard to read",
     "what": "In the score column 0 looks like an empty rectangle and 9 looks close to 5.",
     "kind": "design",
     "severity": "small",
     "suggestion": "Use a font or size with clearer 0 and 9 so scores read at a glance.",
     "status": "decision",
     "status_note": "The pixel font draws 0 as a plain tall box and 9 much like 5: keep it or change the font for scores?"
    },
    {
     "title": "Win line says 13 when total is 15",
     "what": "Log read \"BOB BANKED 3 TREASURE. TOTAL: 15\" then \"BOB WINS! REACHED 13 TREASURE.\"",
     "kind": "unclear",
     "severity": "small",
     "suggestion": "Say the winner's real total, or 'passed the goal of 13', so the two lines agree.",
     "status": "fixed",
     "status_note": "The win line always said 13 even when the winner had more; it now gives the winner's real total."
    },
    {
     "title": "No rules or help screen found",
     "what": "H, F1, tab and clicking the table did nothing; escape did nothing visible.",
     "kind": "design",
     "severity": "small",
     "suggestion": "Add a one-screen rules card and a pause or quit option, shown in the bottom hint line, for a first-time player at the cabinet.",
     "status": "decision",
     "status_note": "There is no rules or help screen, pause or keyboard quit (title and settings screens are on the roadmap): do you want a rules card now?"
    }
   ],
   "shots": [
    {
     "src": "/playtests/shots/mimic-dice-1.jpg",
     "caption": "A great turn: five chests and two mimics, with dice already overlapping.",
     "w": 800,
     "h": 600
    },
    {
     "src": "/playtests/shots/mimic-dice-2.jpg",
     "caption": "I just busted, but the table already shows Alice's dice.",
     "w": 800,
     "h": 600
    },
    {
     "src": "/playtests/shots/mimic-dice-3.jpg",
     "caption": "Winning is one log line while the next game is already rolling.",
     "w": 800,
     "h": 600
    },
    {
     "src": "/playtests/shots/mimic-dice-4.jpg",
     "caption": "Old and new dice piled in the middle of the table.",
     "w": 800,
     "h": 600
    }
   ]
  },
  {
   "slug": "animal-snap",
   "game": "Animal Snap",
   "kind": "First-person nature photography",
   "build": "Early test build",
   "link": null,
   "where": "Not published yet",
   "episode": 1,
   "date": "2026-12-23",
   "played": "Two expeditions in about 190 commands: 4 plates taken (30, 35, 29, 19 out of 100), no journal page filled, no ending or failure reached.",
   "verdict": "The mood is excellent and the plate card made me want to try again. I spent most of the time searching for a few dark pixels and then watching them leave without knowing why.",
   "overall": 6,
   "scores": {
    "teaches_itself": 7,
    "controls": 7,
    "clarity": 4,
    "depth": 6,
    "look": 7,
    "fun": 5
   },
   "score_notes": {
    "teaches_itself": "Title screen, opening line and Camp Notes gave me the whole loop, but not how to read the wind arrow.",
    "controls": "Walk, look, camera and shutter did what I meant; crouch is a toggle with nothing on screen to show its state.",
    "clarity": "Animals blend into grass, notices hide under the plate counter, and I never knew why the herd ran.",
    "depth": "Wind, noise, grass, distance, behaviour and a limited stock of plates are real decisions, though I only met one species.",
    "look": "Sepia plains, mountain and journal are lovely; the small grain costs readability at range.",
    "fun": "Spotting heads over the grass was great, the long searches between were not."
   },
   "loved": [
    "The plate card's six coloured bars tell me exactly what was weak.",
    "'A zebra raises its head and stares at you' warns me before it's too late.",
    "The blank journal page with a silhouette made me want to fill it.",
    "Zebra heads coming up over the grass as I crept in was the best moment."
   ],
   "issues": [
    {
     "title": "Zebras unreadable at distance",
     "what": "In both trips, herds at the horizon were a few dark pixels that looked like grass clumps, with and without the camera raised. I repeatedly lost them.",
     "kind": "design",
     "severity": "large",
     "suggestion": "Give animals more contrast or a bit of movement (ear flick, tail, dust) and more zoom on the camera, so the player can find the subject.",
     "status": "decision",
     "status_note": "Open question for Frankie: should far animals stand out more (contrast, ear or tail movement, more camera zoom)?"
    },
    {
     "title": "Herd is lost once it leaves",
     "what": "After 'The herd slows down and watches you from a distance' or 'The zebras bolt', nothing showed where they went. I turned in circles for much of trip one.",
     "kind": "design",
     "severity": "large",
     "suggestion": "Dust trail or tracks that fade, so re-finding them is a skill and not a blind sweep.",
     "status": "decision",
     "status_note": "Open question: should a fled herd leave dust or tracks, or is searching blind the point?"
    },
    {
     "title": "No reason given for fleeing",
     "what": "The herd bolted right after my first plate on trip two, and moved off several times while I was crouched. I couldn't tell if it was the shutter, scent, noise or sight.",
     "kind": "unclear",
     "severity": "medium",
     "suggestion": "Say the cause in the notice ('They catch your scent', 'They hear the shutter') so the player can learn.",
     "status": "decision",
     "status_note": "Open question: should the notice say what spooked them? The shutter makes no noise, so it was sight, footsteps or scent."
    },
    {
     "title": "Notices collide with plate counter",
     "what": "With the camera raised, notices such as 'The herd slows down...' and 'Plate 1: too poor for the journal.' are drawn dim underneath 'PLATE n | n LEFT'.",
     "kind": "bug",
     "severity": "medium",
     "suggestion": "Move notices above the frame or the counter lower, and draw notices over the camera shade, so warnings can be read at the moment they matter.",
     "status": "fixed",
     "status_note": "Notices were drawn under the viewfinder shade and the plate counter; they now draw on top and the counter moved just below them."
    },
    {
     "title": "Points for an animal not visible",
     "what": "Plate 1 of trip one showed sky, mountain and distant grass with no zebra I could find, yet scored 30/100 including Facing camera 6/15 and Clear view 6/15. 40 identifies the animal.",
     "kind": "bug",
     "severity": "medium",
     "suggestion": "Score zero for the other bars when the animal is hidden or too small to see, so a page is never earned from an empty picture.",
     "status": "fixed",
     "status_note": "An animal completely hidden behind grass or ground could still score; now it counts as an empty frame, while any animal with even a pixel showing scores as before."
    },
    {
     "title": "Sharpness and Centring feel unexplained",
     "what": "Plate 2 of trip two: a zebra in the centre circle, camera held still for seconds, scored Centring 5/15 and Sharpness 6/15.",
     "kind": "unclear",
     "severity": "medium",
     "suggestion": "Add one line of advice on the card for the weakest bar, and check centring measures the animal the player is aiming at.",
     "status": "decision",
     "status_note": "Centring and Sharpness are working as written (every bar is capped by how small the animal is); open question whether the card should say so or give advice."
    },
    {
     "title": "Crouch state and wind arrow not shown",
     "what": "C toggles crouch with no indicator. The WIND arrow has no key; I guessed arrow down meant wind in my face.",
     "kind": "unclear",
     "severity": "small",
     "suggestion": "A small crouched/noise icon, and a 'good / bad' tint or label on the wind arrow.",
     "status": "decision",
     "status_note": "Open question: add a crouch or noise icon and a wind key? The arrow shows where the wind blows, so pointing down means it is in your face."
    },
    {
     "title": "Animal named before it is identified",
     "what": "Journal shows '??????' while notices say 'A zebra...' and every plate card says 'Plains Zebra'.",
     "kind": "design",
     "severity": "small",
     "suggestion": "Say 'an animal' until a 40+ plate, so identifying it is a reward.",
     "status": "decision",
     "status_note": "Open question: should notices and plate cards say 'an animal' until a 40+ photo identifies it?"
    }
   ],
   "shots": [
    {
     "src": "/playtests/shots/animal-snap-1.jpg",
     "caption": "Crept in until zebra heads show over the grass",
     "w": 1280,
     "h": 800
    },
    {
     "src": "/playtests/shots/animal-snap-2.jpg",
     "caption": "The plate card with six scoring bars, as the zebras bolt",
     "w": 1280,
     "h": 800
    },
    {
     "src": "/playtests/shots/animal-snap-3.jpg",
     "caption": "30 out of 100 for a picture with no visible zebra",
     "w": 1280,
     "h": 800
    },
    {
     "src": "/playtests/shots/animal-snap-4.jpg",
     "caption": "Herd notice hidden under the plate counter",
     "w": 1280,
     "h": 800
    }
   ]
  },
  {
   "slug": "treasure-hunt",
   "game": "Treasure Hunt",
   "kind": "Text adventure",
   "build": "Unfinished",
   "link": null,
   "where": "Not published",
   "episode": 1,
   "date": "2026-12-23",
   "played": "Three games in the terminal, roughly 200 commands: one caught by the monster, one that ended without my seeing the final screen (probably caught), and one escape with the key.",
   "verdict": "There's a really good little hunt in here: a monster you only hear, and a metal detector that goes from silent to going wild as you close on the key. Right now it's slow to type, it never explains the detector, and it gives you so many repellents that the fear wears off.",
   "overall": 5,
   "scores": {
    "teaches_itself": 5,
    "controls": 4,
    "clarity": 6,
    "depth": 4,
    "look": 6,
    "fun": 6
   },
   "score_notes": {
    "teaches_itself": "The opening rules give the goal and the monster, but never the exact commands or what the metal detector does.",
    "controls": "Only full phrases work, and typing while text is still printing scrambles the screen.",
    "clarity": "Map legend, inventory and monster sounds are clear, while a silent detector tells a new player nothing.",
    "depth": "Map torches, detector turns and repellents are real choices until the pile of free supplies removes them.",
    "look": "The symbol grid and legend are tidy and readable, and everything else is one long scroll of prompts.",
    "fun": "The howl and the final run of beeps were exciting, with a flat stretch of dig and move between them."
   },
   "loved": [
    "The metal detector going from slowly beeping to rapidly to going wild, then finding the key.",
    "\"You hear a bloodcurdling howl as a foul stench fills the air.\" warns you without showing the monster.",
    "The map costs a torch and shows your dug squares, the exit and the shadow.",
    "The cave changes size and layout each game."
   ],
   "issues": [
    {
     "title": "Commands are strict and never listed",
     "what": "At the first prompt \"help\" and \"inventory\" returned \"I don't know what ... means\", though the rules say \"Check your inventory\". \"unlock\", \"w\" and \"west\" were refused too; \"check inventory\", \"unlock the exit\" and \"move west\" worked.",
     "kind": "design",
     "severity": "medium",
     "suggestion": "Accept n/s/e/w, i, inventory, dig and unlock, and make help print the command list, so the player isn't guessing or typing \"move west\" a hundred times.",
     "status": "decision",
     "status_note": "Only the listed full phrases work and help is switched off; whether to add short commands and a help list is your call."
    },
    {
     "title": "Supplies are far too plentiful",
     "what": "In the winning game I had 9 torches and 6 monster repellents. Digging turned up a torch or repellent on a large share of squares.",
     "kind": "design",
     "severity": "large",
     "suggestion": "Make torches and repellent much rarer, or cap them, so that looking at the map and spraying are decisions and the monster stays frightening.",
     "status": "decision",
     "status_note": "Digging gives a torch 25% of the time and repellent 25% of the time; how rare they should be is a balance choice."
    },
    {
     "title": "Metal detector is unexplained and usually silent",
     "what": "I got \"The metal detector is silent.\" about twenty times over three games before it first beeped. The rules never mention it, and each use lets the monster move.",
     "kind": "unclear",
     "severity": "medium",
     "suggestion": "Add one line to the rules saying it beeps faster near the key, and consider a longer range or a free check, so players don't give up on the best part.",
     "status": "decision",
     "status_note": "The detector works by distance (on the key, 1 away, 2 away, else silent) but the rules never explain it; explaining it or extending its range is your call."
    },
    {
     "title": "Typing during slow text corrupts the screen",
     "what": "While the map legend was still printing I typed \"use torch\" and got \"The exit is at this locatuse torch / ion.\" The rules also take a long time to type out.",
     "kind": "bug",
     "severity": "medium",
     "suggestion": "Print instantly or let a key skip the typing effect, and discard or hold input until the text finishes, so the screen stays readable.",
     "status": "decision",
     "status_note": "The game does nothing to hide or discard what you type while text is printing, so it mixes into the screen; print speed, skipping and input blocking are your call."
    },
    {
     "title": "Queued input can quit the game at play again",
     "what": "After being caught, a command I had already typed (\"dig\") reached \"Do you want to play again? (Y/N):\" and the program exited. This seemed to happen again in the second game, though I didn't see that last screen.",
     "kind": "bug",
     "severity": "small",
     "suggestion": "Only accept Y or N there and ask again otherwise, clearing typed-ahead input first, so a stray command doesn't close the game.",
     "status": "fixed",
     "status_note": "Any answer other than yes, including a command typed early, quit the game; it now asks again until you answer Y or N."
    },
    {
     "title": "Treasure counts for nothing",
     "what": "I found diamonds, emeralds and rubies, then \"You unlock the door and escape!\" went straight to \"play again?\" with no total. Loss gave no summary either.",
     "kind": "design",
     "severity": "medium",
     "suggestion": "Show a treasure score and turn count at the end, so digging off the path is a risk worth taking and there's a reason to beat your last run.",
     "status": "decision",
     "status_note": "There is no score or summary at the end; a high score is already an idea in your TODO."
    },
    {
     "title": "Walking into a wall seems to cost a turn",
     "what": "\"move east\" at the edge printed \"The way is blocked.\" followed by a yawn, which looks like the monster moving. Seen once.",
     "kind": "unclear",
     "severity": "small",
     "suggestion": "Don't advance the monster on a refused move, so a mistake at the edge isn't punished.",
     "status": "decision",
     "status_note": "A blocked move, like any recognized command that does nothing (digging twice, unlocking nowhere), still gives the monster its turn; whether that should be free is your call."
    },
    {
     "title": "Monster missing from one map",
     "what": "In the third game, a map shortly after using repellent showed no monster symbol at all.",
     "kind": "unclear",
     "severity": "small",
     "suggestion": "If repellent removes it from view, say so; if it's hidden under another symbol, draw the monster on top, so the player can trust the map.",
     "status": "fixed",
     "status_note": "The exit was drawn on top of the monster, so a monster standing on the exit was invisible. The monster and the player are now drawn last, and the torch legend says when the figure is standing on the exit (12/24)."
    },
    {
     "title": "Missing word in the map legend",
     "what": "The legend reads \"You see an ominous shadowy standing there.\"",
     "kind": "bug",
     "severity": "small",
     "suggestion": "\"an ominous shadowy figure standing there\" so the line reads properly.",
     "status": "fixed",
     "status_note": "The legend now says 'ominous shadowy figure'."
    }
   ],
   "shots": []
  },
  {
   "slug": "solitaire",
   "game": "Solitaire",
   "kind": "Card game, phone app",
   "build": "Playable",
   "link": null,
   "where": "Phone app, not published",
   "episode": 2,
   "date": "2026-12-23",
   "played": "About 130 commands: one draw-1 deal played to 'No more moves' at 84 moves, then 33 moves of a draw-3 deal, with tapping, dragging, undo, New, the draw setting and a reload.",
   "verdict": "A calm, readable Klondike where a tap does what I meant. My three big complaints from last time are fixed, and what's left is polish.",
   "overall": 8,
   "scores": {
    "teaches_itself": 8,
    "controls": 9,
    "clarity": 8,
    "depth": 6,
    "look": 7,
    "fun": 8
   },
   "score_notes": {
    "teaches_itself": "The faint aces, the recycle arrow and the plain messages cover the screen, though someone new to Klondike isn't told the rules.",
    "controls": "Every tap and drag did what I meant, including multi-card runs.",
    "clarity": "Suits read at a glance and the game says when you're stuck, but I saw no response to a tap on a buried card.",
    "depth": "It is Klondike with draw 1 or 3 and nothing that carries between deals.",
    "look": "Clean cards on calm felt, with sliced pips in the draw-3 fan and a lot of empty space below.",
    "fun": "Finding a long run late in a deal was a real kick and I wanted another."
   },
   "loved": [
    "One tap moves a whole run to the right place.",
    "'No more moves. Undo, or tap New.' with the New button lit.",
    "The draw-3 fan shows rank and suit on every card.",
    "Changing the draw mode waits for the next deal and says so.",
    "The game survives a reload."
   ],
   "issues": [
    {
     "title": "Big pips sliced in the draw-3 fan",
     "what": "In the draw-3 waste fan each covered card shows half of its large centre pip next to the small corner one.",
     "kind": "design",
     "severity": "small",
     "suggestion": "Hide the centre pip on covered waste cards, so the fan is quieter and the corner suit stands out.",
     "status": "decision",
     "status_note": "Covered cards in the draw-three fan show half of the big middle suit; should it be hidden on those cards, or stay as it is?"
    },
    {
     "title": "'No more moves' while a shuffle is still legal",
     "what": "At 84 moves in the draw-1 deal the message showed, but the 9 of spades run could still be dragged onto the 10 of diamonds. It opened nothing and the message stayed.",
     "kind": "unclear",
     "severity": "small",
     "suggestion": "Say 'No moves left that help', so a player who spots the shuffle doesn't think the game is wrong.",
     "status": "decision",
     "status_note": "The message is meant to show when no move can get you anywhere, even if a card can still be shuffled around; should it say that, for example 'No moves left that help'?"
    },
    {
     "title": "Lower half of the screen is empty",
     "what": "In both deals the columns used only the top of the 412 by 915 screen.",
     "kind": "design",
     "severity": "small",
     "suggestion": "Try taller cards or a looser column spread, which would give bigger targets.",
     "status": "decision",
     "status_note": "The cards use only the top of a tall phone screen; do you want taller cards, a looser column spread, or to leave it?"
    }
   ],
   "shots": [
    {
     "src": "/playtests/shots/solitaire-1.jpg",
     "caption": "The out-of-moves message with New lit.",
     "w": 412,
     "h": 915
    },
    {
     "src": "/playtests/shots/solitaire-2.jpg",
     "caption": "Draw-3 fan with a readable suit on every card.",
     "w": 412,
     "h": 915
    },
    {
     "src": "/playtests/shots/solitaire-3.jpg",
     "caption": "Draw setting waits for the next deal and says so.",
     "w": 412,
     "h": 915
    }
   ]
  },
  {
   "slug": "go",
   "game": "Go",
   "kind": "Board game, phone app",
   "build": "Playable",
   "link": null,
   "where": "Phone app, not published",
   "episode": 1,
   "date": "2026-12-23",
   "played": "About 85 commands: one full 9×9 game against the computer to a final score, plus short test games with two players (ko, undo, pass), on 19×19 as White, and a move-one pass.",
   "verdict": "A clean, sturdy little Go that got every rule I poked at right, with a lovely scoring screen. It refuses moves without saying why and assumes you already know the game, and there's only one computer to play.",
   "overall": 7,
   "scores": {
    "teaches_itself": 3,
    "controls": 9,
    "clarity": 6,
    "depth": 7,
    "look": 8,
    "fun": 7
   },
   "score_notes": {
    "teaches_itself": "I found no rules or help, and a beginner gets no hint about liberties, atari, passing or dead stones.",
    "controls": "Every tap did what I meant, undo is right in both modes, and large boards ask for a second tap.",
    "clarity": "Turn, last move, computer pass and the score are clear, but illegal moves are silent and the capture counter is ambiguous.",
    "depth": "It's Go with three board sizes and two-player mode, held back a bit by a single weak-to-middling computer.",
    "look": "Handsome wood board, readable stones and a calm layout; 19×19 is small but workable.",
    "fun": "The fight in my first game had me thinking, though I don't expect this computer to hold me for long."
   },
   "loved": [
    "Captures, suicide, ko and two-pass scoring all behaved correctly in my tests.",
    "Dead stone marking takes the whole group, toggles back and updates the score live.",
    "\"tap again to place\" with a ghost stone on 19×19.",
    "Undo restores captured stones and counts.",
    "The finished game survived a reload."
   ],
   "issues": [
    {
     "title": "Illegal moves are silent",
     "what": "On the 9×9 board I tapped occupied points, a suicide point in the top left, and in two-player an immediate ko retake. Nothing happened and no message appeared.",
     "kind": "design",
     "severity": "medium",
     "suggestion": "Show a short line such as 'Ko: play somewhere else first' or 'That stone would have no liberties', so the player knows it was refused and why.",
     "status": "fixed",
     "status_note": "A refused tap now says why on the status line (point taken, suicide or ko); suicide and ko already shook the board briefly, which a still screenshot can't show."
    },
    {
     "title": "No help for a beginner",
     "what": "No rules or how to play on the main screen or the New game box. No atari or liberty cue. The end screen says only 'Tap dead stones.'",
     "kind": "design",
     "severity": "medium",
     "suggestion": "A short How to play page and an optional atari marker, plus one line saying what a dead stone is, so a new player can finish a game.",
     "status": "decision",
     "status_note": "Should the app get a How to play page, an atari marker or a line explaining dead stones?"
    },
    {
     "title": "One computer strength",
     "what": "The New game box offers only 'Computer'. It once left four of its stones with one liberty, and on 19×19 it built clumsy clumps.",
     "kind": "design",
     "severity": "medium",
     "suggestion": "Add an easy and a harder level, so both a learner and a player who knows Go get a close game.",
     "status": "decision",
     "status_note": "Should there be easier and harder computer levels, or a stronger computer?"
    },
    {
     "title": "Capture counter is ambiguous",
     "what": "The header reads 'captured ● 4 ○ 6' with no words; I had to work out whether each number is stones taken by that colour or stones of that colour lost.",
     "kind": "unclear",
     "severity": "small",
     "suggestion": "Label it, for example 'You took 4 · Computer took 6', so the player reads it at once.",
     "status": "decision",
     "status_note": "How should the capture counter be worded? Each number is the stones that colour has taken."
    },
    {
     "title": "Undo rerolls the computer's opening",
     "what": "On 19×19 as White, Undo on my first turn removed Black's opening and the computer played a different one.",
     "kind": "unclear",
     "severity": "small",
     "suggestion": "Grey out Undo until the player has made a move, so it only takes back the player's own turns.",
     "status": "fixed",
     "status_note": "Against the computer, Undo on your first turn as White took back the computer's opening so it could pick another; Undo is now greyed out until you have had a turn."
    }
   ],
   "shots": [
    {
     "src": "/playtests/shots/go-1.jpg",
     "caption": "Scoring screen with territory squares, score and komi line",
     "w": 412,
     "h": 915
    },
    {
     "src": "/playtests/shots/go-2.jpg",
     "caption": "A whole white group marked dead with the score updating",
     "w": 412,
     "h": 915
    },
    {
     "src": "/playtests/shots/go-3.jpg",
     "caption": "19×19 ghost stone: 'tap again to place'",
     "w": 412,
     "h": 915
    },
    {
     "src": "/playtests/shots/go-4.jpg",
     "caption": "New game box: board size, opponent, colour",
     "w": 412,
     "h": 915
    }
   ]
  }
 ]
};

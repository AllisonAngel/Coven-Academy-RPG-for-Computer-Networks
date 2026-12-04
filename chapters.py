from characters import get_vampire_greeting


def record_clue(player, clue):
    if clue not in player["clues"]:
        player["clues"].append(clue)


def get_current_chapter(player):
    if not player["chapter1_complete"]:
        return 1
    if not player["archives_complete"]:
        return 2
    if not player["messenger_trials_complete"]:
        return 3
    if not player["portal_nexus_complete"]:
        return 4
    if not player["relay_chambers_complete"]:
        return 5
    return 6


def get_journal_response(player):
    if player["clues"]:
        clue_lines = "\n".join(
            f"[x] {clue}" for clue in player["clues"]
        )
    else:
        clue_lines = "No clues discovered yet."

    return f"""
=================================================
CLUES DISCOVERED
=================================================

{clue_lines}
"""


def get_chapter_response(player):
    completed_chapters = []
    if player["chapter1_complete"]:
        completed_chapters.append("[x] Chapter 1")
    if player["archives_complete"]:
        completed_chapters.append("[x] Chapter 2")
    if player["messenger_trials_complete"]:
        completed_chapters.append("[x] Chapter 3")
    if player["portal_nexus_complete"]:
        completed_chapters.append("[x] Chapter 4")
    if player["relay_chambers_complete"]:
        completed_chapters.append("[x] Chapter 5")

    completed_text = "\n".join(completed_chapters)
    if not completed_text:
        completed_text = "No chapters completed yet."

    return f"""
=================================================
CHAPTER PROGRESS
=================================================

Current Chapter: {get_current_chapter(player)}

Completed:

{completed_text}

Current Objective:

{player['objective']}
"""


def get_status_response(player):
    return f"""
=================================================
STATUS
=================================================

Character: {player['name']}

Knowledge: {player['knowledge']}

Current Chapter: {get_current_chapter(player)}

Current Objective: {player['objective']}

Clues Found: {len(player['clues'])}
"""


def get_talk_response(player):
    if player["location"] != "office":
        return "There is nobody important to speak with here."

    vampire_dialogue = get_vampire_greeting(player)

    if not player["library_complete"]:
        response = """
MISS GRAVES

"The Crystal Library should be investigated."

"If the terminal still responds,
there is hope for the Academy Network."

Objective:

Investigate the Crystal Library
"""

    elif player["library_complete"] and player["observatory_complete"]:
        player["chapter1_complete"] = True
        player["objective"] = "Investigate the Grand Archives"

        response = f"""
MISS GRAVES

"Outstanding work, {player['name']}."

"The Library routers are operational."

"The Observatory protocols remain intact."

"That means neither the network edge nor
the protocol systems are responsible."

"Something deeper within the Academy
Network is causing the corruption."

CHAPTER 1 COMPLETE

Knowledge:

{player['knowledge']}

+50 Reputation with Miss Graves

NEW OBJECTIVE:

Investigate the Grand Archives
"""

    else:
        player["objective"] = "Investigate the Observatory"

        response = f"""
MISS GRAVES

"Excellent work, {player['name']}."

"The library terminal still recognizes routers."

"However, reports from the Observatory suggest
communication protocols are behaving strangely."

"I need you to investigate."

NEW OBJECTIVE:

Investigate the Observatory
"""

    return vampire_dialogue + response

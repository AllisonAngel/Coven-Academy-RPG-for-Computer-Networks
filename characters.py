CHARACTERS = {
    "1": "Alexander",
    "2": "Briar",
    "3": "Sasha",
    "4": "Ollie",
    "5": "Tegan"
}


def create_player(choice):
    name = CHARACTERS.get(choice, "Alexander")
    player = {
        "name": name,
        "location": "courtyard",
        "knowledge": 0,
        "objective": "Investigate the Crystal Library",
        "library_complete": False,
        "observatory_complete": False,
        "chapter1_complete": False,
        "archives_complete": False,
        "messenger_trials_complete": False,
        "portal_nexus_complete": False,
        "relay_chambers_complete": False,
        "vampire_greeting_seen": False,
        "clues": []
    }
    return player


def get_vampire_greeting(player):
    if player["name"] not in ("Alexander", "Ollie"):
        return ""
    if player["vampire_greeting_seen"]:
        return ""

    player["vampire_greeting_seen"] = True
    if player["name"] == "Alexander":
        return """
MISS GRAVES

"Crescent Veil Academy rarely admits vampires.
I invited you here, Alexander. My invitation lets
you cross the threshold, and you are welcome."

ALEXANDER

"Getting through the door is one thing. Earning
everyone's trust is another."

"""

    return """
MISS GRAVES

"Vampires are rarely allowed inside Crescent Veil
Academy, Ollie. But I invited you, so the doors
are open to you."

OLLIE

"Then I'll make sure you don't regret it."

"""

from chapters import record_clue


LOCATIONS = {
    "courtyard": {
        "name": "Academy Courtyard",
        "description": "The center of Coven Academy."
    },
    "library": {
        "name": "Crystal Library",
        "description": "Ancient networking books line the shelves."
    },
    "office": {
        "name": "Miss Graves' Office",
        "description": "The headmaster's office overlooking the Academy."
    },
    "observatory": {
        "name": "Protocol Observatory",
        "description": "A tower dedicated to communication protocols."
    },
    "archives": {
        "name": "The Grand Archives",
        "description": "A magical directory service catalogs Academy addresses."
    },
    "training": {
        "name": "Messenger Training Grounds",
        "description": "Students train to send reliable messages in the right order."
    },
    "nexus": {
        "name": "The Portal Nexus",
        "description": "Unstable portals depend on the Academy's network routes."
    },
    "relay": {
        "name": "Underground Relay Chambers",
        "description": "Ancient relay stations carry messages between devices."
    }
}

CHAPTER_REQUIREMENTS = {
    "archives": "chapter1_complete",
    "training": "archives_complete",
    "nexus": "messenger_trials_complete",
    "relay": "portal_nexus_complete"
}


def get_available_location_keys(player):
    available = ["library", "office", "observatory"]
    if player["chapter1_complete"]:
        available.append("archives")
    if player["archives_complete"]:
        available.append("training")
    if player["messenger_trials_complete"]:
        available.append("nexus")
    if player["portal_nexus_complete"]:
        available.append("relay")
    return available


def get_look_response(player):
    location = LOCATIONS[player["location"]]
    paths = [key.upper() for key in get_available_location_keys(player)]
    paths_text = "\n".join(paths)
    return f"""
=================================================
{location["name"]}
=================================================

{location["description"]}

Available Paths:

{paths_text}
"""


def get_map_response(player):
    map_lines = ["Academy Courtyard"]
    map_locations = get_available_location_keys(player)

    for index, destination in enumerate(map_locations):
        connector = "`-- " if index == len(map_locations) - 1 else "|-- "
        map_lines.append(connector + LOCATIONS[destination]["name"])

    map_text = "\n".join(map_lines)
    return f"""
=================================================
ACADEMY MAP
=================================================

{map_text}
"""


def move_player(destination, player):
    if destination not in LOCATIONS:
        return "Unknown location."

    required_chapter = CHAPTER_REQUIREMENTS.get(destination)
    if required_chapter and not player[required_chapter]:
        return "That area is sealed until the previous chapter is complete."

    player["location"] = destination

    if destination == "library":
        return """
=================================================
CRYSTAL LIBRARY
=================================================

The Crystal Library is eerily quiet.

Rows of ancient networking texts sit untouched.

A shattered communication crystal sparks with
strange energy.

A nearby terminal suddenly flickers to life.

NETWORK DIAGNOSTIC AVAILABLE

Type:

PUZZLE
"""

    if destination == "office":
        return """
=================================================
MISS GRAVES' OFFICE
=================================================

Miss Graves studies a massive map of the Academy
Network from her office.

Type:

TALK
"""

    if destination == "observatory":
        return """
=================================================
PROTOCOL OBSERVATORY
=================================================

Broken communication crystals decorate the room.

A glowing archive terminal hums quietly.

PROTOCOL ANALYSIS AVAILABLE

Type:

PROTOCOL
"""

    if destination == "archives":
        record_clue(
            player,
            "Signed note from W: 'I remember our promise, Graves.'"
        )
        record_clue(
            player,
            "Black crescent symbol enclosing the letter W."
        )
        return """
=================================================
THE GRAND ARCHIVES
=================================================

The Academy's magical directory service is failing.

Students know names like CrystalLibrary.coven and
MoonTower.coven, but can no longer locate them.

The archive records suggest someone has been
tampering with Academy address records.

A black crescent enclosing a W is stamped beside
the altered entries. A note in the margin reads:
"I remember our promise, Graves. -W"

DNS LOOKUP AVAILABLE

Type:

DNS
"""

    if destination == "training":
        return """
=================================================
MESSENGER TRAINING GROUNDS
=================================================

Magical messages are disappearing.

Some arrive twice. Some arrive out of order.
Some never arrive at all.

A Vampire Courier is corrupting transmissions.

One corrupted message repeats a private phrase:
"The moonlit gate remembers."

ACK TRIAL AVAILABLE

Type:

ACK
"""

    if destination == "nexus":
        record_clue(
            player,
            "Altered route tables carry the crescent-and-W mark."
        )
        return """
=================================================
THE PORTAL NEXUS
=================================================

The Academy's portal network is unstable.

Routes no longer lead where they should, and
students are being transported across campus
incorrectly.

A dark crescent mark appears on the altered route
table, beside the initial W.

ROUTE ANALYSIS AVAILABLE

Type:

ROUTE
"""

    if destination == "relay":
        record_clue(
            player,
            "Dark magic flickers around the relay panel."
        )
        return """
=================================================
UNDERGROUND RELAY CHAMBERS
=================================================

Ancient relay stations beneath the Academy are
failing. Messages reach the wrong devices.

The same crescent-and-W mark is burned into a
relay panel. Dark magic flickers around it.

FRAME DIAGNOSTIC AVAILABLE

Type:

FRAME
"""

    return f"""
You travel to {LOCATIONS[destination]["name"]}.
"""

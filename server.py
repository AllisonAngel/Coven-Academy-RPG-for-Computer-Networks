import socket

from chapters import (
    get_chapter_response,
    get_journal_response,
    get_status_response,
    get_talk_response
)
from characters import CHARACTERS, create_player
from locations import get_look_response, get_map_response, move_player
from puzzles import PUZZLE_COMMANDS, handle_puzzle


HOST = "127.0.0.1"
PORT = 5555

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print(f"Server running on {HOST}:{PORT}")

conn, addr = server.accept()

print(f"Connected by {addr}")

character_options = "\n".join(
    f"{key}) {name}" for key, name in CHARACTERS.items()
)

intro = f"""
=================================================
                 COVEN ACADEMY
=================================================

Miss Graves gazes out over the Academy grounds.

Something is wrong.

Messages between towers have stopped arriving.

Portal routes are failing.

Entire sections of the Academy Network have become
unreachable.

Miss Graves turns toward you.

"Someone is attacking our network."

"We need your help."

Choose a character:

{character_options}
"""

conn.send(intro.encode())

choice = conn.recv(1024).decode().strip()
player = create_player(choice)

welcome = f"""
Welcome, {player['name']}.

Miss Graves nods.

"Excellent."

The Academy Network is in danger.

Current Objective:

Investigate the Crystal Library

Available Commands:

LOOK
MOVE LIBRARY
MOVE OFFICE
MOVE OBSERVATORY
STATUS
JOURNAL
CHAPTER
MAP
HELP
QUIT

Additional chapter locations unlock as you progress.
"""

conn.send(welcome.encode())

while True:

    command = conn.recv(1024).decode().strip().upper()

    if command == "LOOK":

        response = get_look_response(player)
        conn.send(response.encode())

    elif command.startswith("MOVE"):

        parts = command.split()

        if len(parts) < 2:
            conn.send("Move where?".encode())
            continue

        response = move_player(parts[1].lower(), player)
        conn.send(response.encode())

    elif command in PUZZLE_COMMANDS:

        response = handle_puzzle(command, player, conn)
        conn.send(response.encode())

    elif command == "TALK":

        response = get_talk_response(player)
        conn.send(response.encode())

    elif command in ("JOURNAL", "LORE"):

        response = get_journal_response(player)
        conn.send(response.encode())

    elif command == "CHAPTER":

        response = get_chapter_response(player)
        conn.send(response.encode())

    elif command == "MAP":

        response = get_map_response(player)
        conn.send(response.encode())

    elif command == "STATUS":

        response = get_status_response(player)
        conn.send(response.encode())

    elif command == "HELP":

        response = """
=================================================
COMMANDS
=================================================

LOOK

MOVE LIBRARY

MOVE OFFICE

MOVE OBSERVATORY

MOVE ARCHIVES

MOVE TRAINING

MOVE NEXUS

MOVE RELAY

STATUS

JOURNAL

LORE

CHAPTER

MAP

PUZZLE

PROTOCOL

DNS

ACK

ROUTE

FRAME

TALK

QUIT
"""

        conn.send(response.encode())

    elif command == "QUIT":

        conn.send("Goodbye, student.".encode())
        break

    else:

        conn.send("Unknown command.".encode())

conn.close()
server.close()

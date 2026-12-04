from chapters import record_clue


PUZZLE_COMMANDS = {
    "PUZZLE",
    "PROTOCOL",
    "DNS",
    "ACK",
    "ROUTE",
    "FRAME"
}


def handle_puzzle(command, player, conn):
    if command == "PUZZLE":
        if player["location"] != "library":
            return "There is no puzzle available here."

        puzzle = """
=================================================
NETWORK DIAGNOSTIC
=================================================

Which of the following is a router?

A) Dormitory Terminal
B) Observatory Router
C) Library Workstation
D) Student Laptop

Type:

A
B
C
D
"""
        conn.send(puzzle.encode())
        answer = conn.recv(1024).decode().strip().upper()

        if answer == "B":
            player["knowledge"] += 10
            player["library_complete"] = True
            player["objective"] = "Report findings to Miss Graves"
            return f"""
CORRECT!

The Observatory Router forwards packets
throughout the Academy Network.

+10 Knowledge

You recover diagnostic information from
the library terminal.

Objective Updated:

Report findings to Miss Graves

Current Knowledge:
{player["knowledge"]}
"""

        return """
INCORRECT

The correct answer was:

B) Observatory Router

Routers forward packets between networks.
"""

    if command == "PROTOCOL":
        if player["location"] != "observatory":
            return "There is no protocol terminal here."

        puzzle = """
=================================================
PROTOCOL ANALYSIS
=================================================

What does a protocol define?

A) Device ownership

B) Message format, message order,
   and actions taken

C) Signal strength

D) Distance between hosts
"""
        conn.send(puzzle.encode())
        answer = conn.recv(1024).decode().strip().upper()

        if answer == "B":
            player["knowledge"] += 10
            player["observatory_complete"] = True
            player["objective"] = "Return to Miss Graves"
            return f"""
CORRECT!

Protocols define:

- Message format
- Message order
- Actions taken

+10 Knowledge

Current Knowledge:

{player["knowledge"]}

Objective Updated:

Return to Miss Graves
"""

        return """
INCORRECT

Correct Answer:

B) Message format, message order,
and actions taken
"""

    if command == "DNS":
        if player["location"] != "archives":
            return "There is no DNS terminal here."

        puzzle = """
=================================================
THE DNS ARCHIVES
=================================================

You wish to connect to:

observatory.coven

What must be performed first?

A) DNS Lookup
B) Packet Drop
C) TCP ACK
D) Routing Loop
"""
        conn.send(puzzle.encode())
        answer = conn.recv(1024).decode().strip().upper()

        if answer in ("A", "DNS LOOKUP"):
            player["knowledge"] += 10
            player["archives_complete"] = True
            player["objective"] = "Investigate the Messenger Training Grounds"
            return """
CORRECT!

DNS looks up the address associated with a name
before the client can connect to the server.

The archive records reveal deliberate tampering
with Academy address records.

This is sabotage, not random failure.

The note's handwriting matches a message Miss
Graves once kept among her personal papers.

+10 Knowledge

Chapter 2 Complete
"""

        return """
INCORRECT

The correct answer is:

A) DNS Lookup
"""

    if command == "ACK":
        if player["location"] != "training":
            return "There is no messenger trial here."

        puzzle = """
=================================================
THE MESSENGER TRIALS
=================================================

Packet Sent

What should be returned?

A) ACK
B) DNS
C) Router
D) Frame
"""
        conn.send(puzzle.encode())
        answer = conn.recv(1024).decode().strip().upper()

        if answer in ("A", "ACK"):
            player["knowledge"] += 10
            player["messenger_trials_complete"] = True
            player["objective"] = "Investigate the Portal Nexus"
            record_clue(
                player,
                "Corrupted message from W: 'We built this together' and mentions Graves."
            )
            return """
CORRECT!

An ACK confirms that a packet was received.
The Vampire Courier's corrupted transmissions
cannot hide from reliable acknowledgments.

A second message follows the ACK:
"We built this together. You still trust the old routes, Graves. -W"

+10 Knowledge

Chapter 3 Complete
"""

        return """
INCORRECT

The correct answer is:

A) ACK
"""

    if command == "ROUTE":
        if player["location"] != "nexus":
            return "There is no route analysis here."

        puzzle = """
=================================================
THE PORTAL NEXUS
=================================================

Choose the shortest path:

A) Office -> Library -> Observatory
   Cost = 8

B) Office -> Archives -> Observatory
   Cost = 5

Type A or B.
"""
        conn.send(puzzle.encode())
        answer = conn.recv(1024).decode().strip().upper()

        if answer == "B":
            player["knowledge"] += 10
            player["portal_nexus_complete"] = True
            player["objective"] = "Investigate the Underground Relay Chambers"
            return """
CORRECT!

The Archives route costs 5, so it is the
shortest path.

The altered route bears the same dark crescent
and W mark. Miss Graves recognizes it as belonging
to someone she once trusted.

The corruption originates deeper within
the network.

+10 Knowledge

Chapter 4 Complete
"""

        return """
INCORRECT

The best route is:

B) Office -> Archives -> Observatory
   Cost = 5
"""

    if command == "FRAME":
        if player["location"] != "relay":
            return "There is no frame diagnostic here."

        puzzle = """
=================================================
THE RELAY CHAMBERS
=================================================

Frame Destination:

00:1A:2B

Which device should receive it?

Relay station
"""
        conn.send(puzzle.encode())
        answer = conn.recv(1024).decode().strip().upper()

        if answer == "RELAY STATION":
            player["knowledge"] += 10
            player["relay_chambers_complete"] = True
            player["objective"] = "Restore the Academy Network"
            return f"""
CORRECT!

The frame is delivered to the relay station.

The dark mark pulses, and a voice echoes through
the chamber:
"You should have stayed out of this, Graves."

+10 Knowledge

Chapter 5 Complete

=================================================
CHAPTER 6: THE CONGESTION CRISIS
=================================================

Something floods the Academy Network.
Communication slows, portals lag, and messages
disappear.

The Network Devourer, a monstrous corruption
feeding on network traffic, emerges.

=================================================
THE FINAL CHAPTER: WILLIAM, THE CORRUPTOR
=================================================

Miss Graves discovers the truth: the network
wasn't simply failing. Someone has been attacking
every layer:

Application Layer
Transport Layer
Network Layer
Link Layer

WILLIAM

"We were friends before we built this network,"
Miss Graves says. "We designed it together, and I
trusted you with every part of it."

"You chose the Academy over me," William replies.

"I chose to protect its students. When your dark
magic began consuming the network, I couldn't let
you bind every layer to your will."

William wields dark magic to corrupt all layers at
once. Using everything learned, {player['name']}
restores the Academy Network.

FINAL CHAPTER COMPLETE

Knowledge:

{player['knowledge']}
"""

        return """
INCORRECT

The frame should be delivered to:

Relay station
"""

    return "Unknown puzzle command."

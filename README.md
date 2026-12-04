Project Purpose
Coven Academy is a TCP client-server role-playing game written in Python that teaches networking concepts through gameplay. Players can select a character to play as, then navigate failures throughout the academy network. This game combines networking concepts with a narrative adventure in which players will explore locations, collect clues, complete objectives, and uncover the source of a network corruption in the academy. 
Architecture and Roles
This project uses a TCP client-server architecture. The server tracks game states, player progress, clues, knowledge points, and whether you’ve completed a puzzle. The client connects through TCP Sockets, displays information to the player, accepts commands, and sends requests to the server. 
Network Communication Example
Example interaction: Client -> MOVE LIBRARY. Server -> CRYSTAL LIBRARY. Client -> PUZZLE. Server -> NETWORK DIAGNOSTIC. Client -> B. Server -> CORRECT and updates the player objective. This shows how commands and responses travel across the TCP connection while the server controls your progression and how well you’ve done so far through the puzzles.
File Organization
The server (server.py) handles networking and the main game loop. The client (client.py) manages the user interface [aka what the player will see and interact with] and the TCP connection. The characters (characters.py) module manages the character selection. The chapters (chapters.py) module controls objectives, journals, chapter progression, and dialogue. The locations (locations.py) module includes locations, movement, maps, and unlock conditions. The puzzles (puzzles.py) module contains networking-themed educational challenges and whether you’ve gotten the answer right.
Networking Topics by Chapter
Chapter 1 focuses on routers and protocols. Chapter 2 focuses on DNS and application-layer concepts. Chapter 3 focuses on TCP acknowledgments and reliable communication. Chapter 4 focuses on routing and path selection. Chapter 5 focuses on frames and link-layer communication. Each chapter contains part of the overarching narrative and puzzles which reinforce networking concepts. 
Implemented Features
The completed project includes character selection, TCP client-server communication, chapter progression, unlockable locations, objective tracking, map and journal systems, clue discovery, knowledge points, educational networking puzzles, and a story-driven campaign involving Miss Graves and the mystery surrounding William the Corruptor.

Limitations and Future Work
The current project supports a single active client connection and stores game data in memory while the server is running. It runs in the terminal, which means you’ll need to open two terminals: one for the server and the other for the client. Some future modifications could include saving/loading, support for multiple clients running at the same time, more chapters, expanded puzzles, and multiplayer functionality.
Conclusion
Coven Academy demonstrates networking concepts by using a TCP client-server application while presenting the material in an interactive and engaging format. By combining programming, networking, and storytelling, the project allows players to apply classroom concepts while participating in a narrative-driven adventure.


Hidden Treasure of Kyrgyzstan

Technical Documentation

1. Project Overview

Hidden Treasure of Kyrgyzstan is a text-based adventure game developed in Python. The player explores different locations in Kyrgyzstan, interacts with characters, completes tasks, collects items, and unlocks new chapters.

The purpose of the game is to provide an interactive adventure experience while introducing the player to locations, culture, and adventures in Kyrgyzstan.

2. Code Hosting

The source code is hosted on GitHub.

GitHub Repository: [Insert your GitHub repository link here]

The repository contains the Python source files required to run the game.

3. External Services

The game does not require external services, APIs, or databases. It runs locally on the user's computer.

GitHub is used for source code hosting and version control.

4. Languages and Technologies

Python 3

Object-Oriented Programming (OOP)

Classes and objects

Functions

Conditional statements

Loops

Lists

Modules and imports

5. System Requirements and Supported Applications

System requirements:

Python 3 installed

Windows, macOS, or Linux

Terminal or command-line application

Supported applications for running or editing the project:

Python IDLE

Visual Studio Code

PyCharm

Terminal

The game does not require an internet connection to run locally.

6. Coding and Naming Conventions

The project follows basic Python naming conventions.

Function names use lowercase letters and underscores, such as get_nickname() and get_choice().

Variable names use lowercase letters and underscores.

Class names use PascalCase, such as Player.

Chapter files use lowercase names, such as chapter1.py.

Each chapter is stored in a separate Python file.

Code is divided into functions to make it easier to read, maintain, and reuse.

7. Project Architecture

The game is divided into multiple Python modules.

main.py

The main program. It starts the game, creates the player, controls chapter navigation, manages replay options, and handles returning to previous chapters.

player.py

Contains the Player class. The player object stores the player's nickname, inventory, and unlocked chapter information.

functions.py

Contains shared functions for user input, including nickname entry and menu choices.

chapter1.py

Contains the first chapter of the adventure, which takes place in Bishkek. The player explores the location and completes tasks to progress.

chapter2.py

Contains the second chapter, which takes place around Issyk-Kul. The player continues the adventure and completes additional tasks.

chapter3.py

Contains the third chapter of the adventure.

chapter4.py

Contains the fourth chapter. The chapter may use items collected by the player, such as the Ancient Key, depending on the game's progression.

chapter5.py

Contains the fifth and final chapter of the adventure.

8. How to Run the Program

Download or clone the project from GitHub.

Extract the project folder if it was downloaded as a ZIP file.

Open the project folder in a Python IDE or terminal.

Make sure Python is installed.

Open the terminal inside the project directory.

Run the following command:

python3 main.py

Enter your nickname when prompted.

Follow the instructions displayed in the game.

9. Gameplay and Navigation

The player starts from the first chapter.

During the adventure, the player can:

Explore locations.

Interact with characters.

Complete tasks and challenges.

Collect items.

Unlock additional chapters.

Replay chapters.

Return to previous chapters when available.

Exit the game.

The game uses a menu system to allow the player to select available actions and navigate through the adventure.

10. Error Handling and Maintenance

The game uses input validation to help prevent invalid user input.

The program checks player choices and requests valid input when necessary. If the player enters an invalid choice, the game displays an error message and provides another opportunity to enter a valid choice.

To maintain the game:

Check that all chapter files exist.

Make sure imported functions and classes have the correct names.

Verify that chapter progression works correctly.

Test player inventory and unlocked chapter logic.

Test all menu options.

Run the game after making changes to confirm that no errors occur.

11. Future Improvements

Possible future improvements include:

Adding more locations in Kyrgyzstan.

Adding more tasks and challenges.

Improving the story and character interactions.

Adding additional inventory items.

Improving the user interface.

Adding save and load functionality.

12. Project Author

Developer: Islam Syndanbekov


Project: Hidden Treasure of Kyrgyzstan

Course: Python Programming


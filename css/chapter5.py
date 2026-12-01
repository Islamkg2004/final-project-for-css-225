from functions import get_choice, solve_task


def chapter5(player):
    print("\n================================")
    print("      CHAPTER 5: FINAL TREASURE")
    print("================================")

    print("\nYou follow the final clue.")
    print("You reach a beautiful place high in the mountains.")
    print("You see a mysterious treasure chest.")

    print("\n1. Examine the treasure chest")
    print("2. Read the final clue")
    print("3. Look around the mountains")

    choice = get_choice()

    if choice == "1":
        print("\nThe treasure chest is covered with ancient symbols.")

    elif choice == "2":
        print("\nThe clue says:")
        print("The treasure can only be found by someone")
        print("who understands the beauty of Kyrgyzstan.")

    elif choice == "3":
        print("\nYou see beautiful mountains all around you.")
        print("You believe the treasure is close.")

    else:
        print("\nYou look around and find an ancient inscription.")

    print("\nThe conversation is over.")
    print("You must solve the final riddle!")

    solve_task(
        "I am very tall and covered with snow.\n"
        "I am part of the Kyrgyz landscape. What am I?",
        ["1. A lake", "2. A mountain", "3. A desert"],
        "2"
    )

    print("\n================================")
    print("       CONGRATULATIONS!")
    print("================================")

    print("You found the Hidden Treasure of Kyrgyzstan!")
    print("You completed your adventure,", player.nickname, "!")

    player.add_item("Hidden Treasure")
    player.show_inventory()

    print("\nYou completed all five chapters!")

    return 0


if __name__ == "__main__":
    from player import Player
    chapter5(Player("Test"))
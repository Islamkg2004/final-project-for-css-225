from functions import get_choice, solve_task


def chapter4(player, has_key):
    print("\n================================")
    print("       CHAPTER 4: HIDDEN CAVE")
    print("================================")

    print("\nYou finally find the hidden cave.")
    print("Inside, you see an ancient treasure chest.")

    print("\nInside the Cave:")
    print("1. Introduce yourself")
    print("2. Ask about the treasure")
    print("3. Examine the chest")

    choice = get_choice()

    if choice == "1":
        print("\nYou:")
        print("I am", player.nickname)
        print("I traveled across Kyrgyzstan to find this treasure.")

    elif choice == "2":
        print("\nYou discover an inscription on the cave wall:")
        print("Only those who understand the history of this land")
        print("can discover the secret of the treasure.")

    elif choice == "3":
        print("\nYou examine the ancient chest.")

        if has_key:
            print("You have the Ancient Key!")
            print("The chest is ready to be opened.")
        else:
            print("The chest is locked.")
            print("You need an ancient key.")

    else:
        print("\nInvalid choice.")
        print("You discover an ancient inscription.")

    print("\nThe conversation is over.")
    print("You must solve the cave challenge.")

    solve_task(
        "Which country are you exploring in this adventure?",
        ["1. Kazakhstan", "2. Kyrgyzstan", "3. Uzbekistan"],
        "2"
    )

    if has_key:
        print("\nYou use the Ancient Key to open the chest!")
        print("Inside, you find a clue leading to the final treasure.")

        player.add_item("Final Treasure Clue")
        player.unlocked_chapter = 5

        print("\nYou successfully completed Chapter 4!")
        return 5

    else:
        print("\nYou completed the challenge, but you don't have the key.")
        print("You must return to the Mountain Village.")

        return 3


if __name__ == "__main__":
    from player import Player

    test_player = Player("Test")
    test_player.add_item("Ancient Key")
    chapter4(test_player, True)
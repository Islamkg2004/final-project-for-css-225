from functions import get_choice, solve_task


def chapter3(player):
    print("\n================================")
    print("    CHAPTER 3: MOUNTAIN VILLAGE")
    print("================================")

    print("\nYou arrive at a small mountain village.")
    print("You meet an Elder.")

    print("\nElder:")
    print("Welcome to our village. What do you want to know?")

    print("\n1. Ask about the hidden cave")
    print("2. Ask about the ancient treasure")
    print("3. Ask about the old key")

    choice = get_choice()

    if choice == "1":
        print("\nElder:")
        print("There is a hidden cave deep in the mountains.")
        print("Many travelers have tried to find it.")

    elif choice == "2":
        print("\nElder:")
        print("The treasure is protected by an ancient mystery.")
        print("Only a brave traveler can discover it.")

    elif choice == "3":
        print("\nElder:")
        print("I have an old key.")
        print("It may open the treasure chest inside the cave.")
        player.add_item("Ancient Key")

    else:
        print("\nInvalid choice.")
        print("The Elder tells you about the hidden cave.")

    print("\nThe conversation is over.")
    print("The Elder gives you a challenge.")

    solve_task(
        "What is the tallest mountain in Kyrgyzstan?",
        ["1. Lenin Peak", "2. Khan Tengri", "3. Jengish Chokusu"],
        "3"
    )

    print("\nYou successfully completed Chapter 3!")

    player.add_item("Ancient Key")
    player.unlocked_chapter = 4

    return 4


if __name__ == "__main__":
    from player import Player
    chapter3(Player("Test"))
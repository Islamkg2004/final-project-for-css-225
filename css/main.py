from functions import get_nickname, get_choice
from player import Player
from chapter1 import chapter1
from chapter2 import chapter2
from chapter3 import chapter3
from chapter4 import chapter4
from chapter5 import chapter5


def play_chapter(player, chapter_number):

    if chapter_number == 1:
        chapter1(player)

    elif chapter_number == 2:
        chapter2(player)

    elif chapter_number == 3:
        chapter3(player)

    elif chapter_number == 4:
        has_key = "Ancient Key" in player.inventory
        chapter4(player, has_key)

    elif chapter_number == 5:
        chapter5(player)


def chapter_menu(player, current_chapter):

    while True:

        print("\n================================")
        print("        CHAPTER MENU")
        print("================================")
        print("1. Replay current chapter")

        if current_chapter < 5:
            print("2. Go to next chapter")

        if current_chapter > 1:
            print("3. Return to previous chapter")

        print("4. Exit game")

        choice = get_choice()

        if choice == "1":
            return current_chapter

        elif choice == "2":
            if current_chapter < player.unlocked_chapter:
                return current_chapter + 1
            else:
                print("\nThe next chapter is locked!")

        elif choice == "3":
            if current_chapter > 1:
                return current_chapter - 1
            else:
                print("\nThere is no previous chapter!")

        elif choice == "4":
            return 0

        else:
            print("\nInvalid choice. Please try again.")


def play_game(player):

    current_chapter = 1

    while current_chapter != 0:

        play_chapter(player, current_chapter)

        # Unlock next chapter after completing current chapter
        if current_chapter < 5:
            player.unlocked_chapter = max(
                player.unlocked_chapter,
                current_chapter + 1
            )

        current_chapter = chapter_menu(player, current_chapter)


def main():

    print("================================")
    print("  HIDDEN TREASURE OF KYRGYZSTAN")
    print("================================")

    nickname = get_nickname()

    while True:

        player = Player(nickname)

        print("\nWelcome,", nickname + "!")
        print("Your adventure is about to begin!")

        play_game(player)

        print("\n========== GAME OVER ==========")
        print("Thank you for playing,", nickname + "!")

        print("\nWould you like to play again?")
        print("1. Yes, start a new game")
        print("2. No, exit the game")

        choice = get_choice()

        if choice == "1":
            print("\nStarting a new adventure!")
            continue

        elif choice == "2":
            print("\nGoodbye,", nickname + "!")
            break

        else:
            print("\nInvalid choice. The game will close.")
            break


if __name__ == "__main__":
    main()
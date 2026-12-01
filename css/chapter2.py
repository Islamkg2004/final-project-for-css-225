
from functions import get_choice, solve_task


def chapter2(player):
    print("\n================================")
    print("       CHAPTER 2: ISSYK-KUL")
    print("================================")

    print("\nAfter leaving Bishkek, you begin your journey to Issyk-Kul.")
    print("After a long trip, you finally arrive near the beautiful lake.")
    print("You walk along the shore and enjoy the fresh air.")
    print("You are hungry, so you start looking for something to eat.")

    print("\nYou see a local seller near the lake.")
    print("He is selling fresh cooked corn.")

    print("\nCorn Seller:")
    print("Hello, traveler! Would you like to buy some corn?")
    print("It is fresh and delicious!")

    print("\nYou decide to buy some corn.")

    print("\nCorn Seller:")
    print("Before I sell you corn, you need to solve one small task!")

    solve_task(
        "How much is 3 + 15?",
        ["1. 18", "2. 35", "3. 40"],
        "1"
    )

    print("\nCorn Seller:")
    print("Correct! Here is your fresh corn.")

    print("\nYou enjoy eating your corn near the lake.")
    print("While eating, you notice a fisherman sitting near the water.")
    print("He is repairing his fishing net and looking at the lake.")

    print("\nYou decide to approach him.")

    print("\nFisherman:")
    print("Hello, traveler! What brings you to Issyk-Kul?")

    print("\n1. Ask about the lake")
    print("2. Ask about hidden treasure")
    print("3. Ask about the mountains")

    choice = get_choice()

    if choice == "1":
        print("\nFisherman:")
        print("Issyk-Kul is one of the most beautiful places in Kyrgyzstan.")
        print("Many people come here to relax and enjoy the lake.")
    elif choice == "2":
        print("\nFisherman:")
        print("Hidden treasure? Hmm...")
        print("I heard an old story about treasure hidden in the mountains.")
        print("But you need to find someone who knows the ancient legends.")
    elif choice == "3":
        print("\nFisherman:")
        print("The mountains are beautiful, but the journey can be difficult.")
        print("You should always prepare before traveling.")

    print("\nFisherman:")
    print("I know an old man who lives in a mountain village.")
    print("He knows many stories about Kyrgyzstan and its hidden places.")
    print("You should find him if you are looking for treasure.")

    print("\nYou thank the fisherman.")
    print("He points toward a mountain village.")

    print("\n================================")
    print("          CHAPTER 2 TASK")
    print("================================")

    solve_task(
        "How much is 12 * 3?",
        ["1. 36", "2. 32", "3. 24"],
        "1"
    )

    print("\nYou successfully completed Chapter 2!")
    print("You are ready to travel to the mountain village.")

    player.unlocked_chapter = 3

    print("\nChapter 3 is now unlocked!")

    return 3


if __name__ == "__main__":
    from player import Player

    test_player = Player("Test")
    chapter2(test_player)

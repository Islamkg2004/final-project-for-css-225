from functions import get_choice, solve_task


def chapter1(player):
    print("\n================================")
    print("       CHAPTER 1: BISHKEK")
    print("================================")

    print("\nYou arrive in Bishkek, the capital of Kyrgyzstan.")
    print("You start walking around the city and exploring the streets.")

    print("\nAfter walking for a long time, you become thirsty.")
    print("You see a street vendor selling traditional Kyrgyz drinks.")

    print("\nStreet Vendor:")
    print("Welcome! What would you like to drink?")
    print("1. Shoro")
    print("2. Tan")
    print("3. Aralash")

    choice = get_choice()

    if choice == "1":
        drink = "Shoro"

    elif choice == "2":
        drink = "Tan"

    elif choice == "3":
        drink = "Aralash"

    else:
        print("\nInvalid choice. You choose Shoro.")
        drink = "Shoro"

    print("\nYou chose", drink + ".")

    print("\nStreet Vendor:")
    print("Before I sell you", drink + ",")
    print("you must solve one small task!")

    solve_task(
        "Solve this math problem: 15 + 10 = ?",
        ["1. 20", "2. 25", "3. 30"],
        "2"
    )

    print("\nStreet Vendor:")
    print("Correct! Here is your", drink + ".")

    print("\nYou enjoy your drink and continue walking through Bishkek.")
    print("After some time, you see an old traveler sitting near the road.")
    print("He looks like someone who knows many stories.")

    print("\nOld Traveler:")
    print("Hello, young traveler!")
    print("Are you exploring Bishkek?")
    print("You look like someone searching for an adventure.")

    print("\n1. Ask about the hidden treasure")
    print("2. Ask about the mountains")
    print("3. Ask for travel advice")

    choice = get_choice()

    if choice == "1":
        print("\nOld Traveler:")
        print("Many years ago, I heard a story about hidden treasure.")
        print("Somewhere in the mountains of Kyrgyzstan.")
        print("Nobody knows its exact location.")

    elif choice == "2":
        print("\nOld Traveler:")
        print("The mountains are beautiful but difficult to explore.")
        print("You must be prepared before starting your journey.")

    elif choice == "3":
        print("\nOld Traveler:")
        print("Take food, water, and warm clothes.")
        print("Never travel through the mountains without preparation.")

    else:
        print("\nOld Traveler:")
        print("Be careful on your journey.")
        print("The mountains can be difficult to explore.")

    print("\nOld Traveler:")
    print("If you are looking for treasure,")
    print("you should travel to Issyk-Kul.")
    print("There is a fisherman who knows an old legend.")
    print("He might help you find your next clue.")

    print("\nYou thank the Old Traveler.")
    print("You are now ready to continue your adventure.")

    print("\n================================")
    print("          CHAPTER 1 TASK")
    print("================================")

    solve_task(
        "What is the capital city of Kyrgyzstan?",
        ["1. Osh", "2. Bishkek", "3. Karakol"],
        "2"
    )

    print("\nYou successfully completed Chapter 1!")
    print("You are ready to travel to Issyk-Kul.")

    print("\nOld Traveler:")
    print("You answered my question correctly.")
    print("I have something that might help you on your journey.")
    print("Take this ancient key. It may open something important.")

    player.add_item("Ancient Key")

    player.unlocked_chapter = 2

    print("\nYour inventory:")
    player.show_inventory()

    print("\nChapter 2 is now unlocked!")

    return 2


if __name__ == "__main__":
    from player import Player

    test_player = Player("Test")
    chapter1(test_player)
def get_choice():
    return input("\nEnter your choice: ")


def get_nickname():
    nickname = input("\nEnter your nickname: ")

    while nickname.strip() == "":
        nickname = input("Nickname cannot be empty. Enter again: ")

    return nickname


def solve_task(question, options, correct_answer):
    print("\n================================")
    print("          CHAPTER TASK")
    print("================================")
    print(question)

    for option in options:
        print(option)

    while True:
        answer = get_choice()

        if answer == correct_answer:
            print("\nCorrect! You completed the task!")
            return True
        else:
            print("\nIncorrect answer! Try again.")


def ask_chapter_again():
    while True:
        print("\n1. Try this chapter again")
        print("2. Continue to the next chapter")

        choice = get_choice()

        if choice == "1":
            return True
        elif choice == "2":
            return False
        else:
            print("Invalid choice. Try again.")
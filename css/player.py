class Player:
    def __init__(self, nickname):
        self.nickname = nickname
        self.inventory = []
        self.unlocked_chapter = 1

    def add_item(self, item):
        if item not in self.inventory:
            self.inventory.append(item)
            print(item + " added to inventory!")

    def show_inventory(self):
        print("\n===== INVENTORY =====")

        if len(self.inventory) == 0:
            print("Your inventory is empty.")
        else:
            for item in self.inventory:
                print("-", item)
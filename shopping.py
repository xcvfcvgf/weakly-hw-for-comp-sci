class Basket:

    def __init__(self):
        users_name = str(input("Please enter your name/ user name"))
        self.name = users_name
        self.filename = users_name + "_basket.txt"
        try:
            with open(self.filename, "r") as file:
                self.basket = file.readlines()
        except FileNotFoundError:
            with open(self.name + "_basket.txt", "w") as file:
                file.write("")



    def loading(self):
        print("Turning on")
        print("Loading...")
        print("Hello," + self.name )
        print("hope you are ready to buy some clothes!")
        print("Loading...")

    def ask(self):
        print("HOMEPAGE")
        print("What would you like to do now?")
        print("Check your basket?")
        print("Buy some new clothes?")
        print("Or finish?")

        answer = input("Please type your answer: ").lower()

        if answer == "check my basket" or answer == "check the basket":
            self.check_basket()

        elif answer == "buy some new clothes":
            self.add_an_item()

        elif answer == "finish":
            print("Goodbye!")

        else:
            print("Invalid option. Please try again.")

    def check_basket(self):

        print("your basket")
        print(self.basket)
        chose = str(input("what would you like to do now?"
                          "go back to homepage?"
                          "remove an item"
                          "add item"
                          "calculate total cost?"))
        if chose.lower == "go back to homepage":
            self.ask()
        elif chose.lower == "remove an item":
            self.revove_an_item()
        elif chose.lower == "add item":
            self.add_an_item()
        elif chose.lower == "calculate total cost?":
            self.total_cost()


    def remove_an_item(self):
        clothes = input("Write the name of the item which you would like to remove from your basket")
        if clothes in self.basket:
            self.basket.remove(clothes)
        else:
            print("Sorry... your item was not found")

        go = str(input("would you like to go back to homepage"))

        if go.lower == "yes":
            self.ask()
        else:
            print ("ok, then bye")

    def add_an_item(self):
        with open(catalog.txt, "r") as file:
            items = file.readlines()
            print(items)

        print("please chose an item from a catalog")
        clothes = input("Write the name of the item which you would like to remove from your basket")
        if clothes in self.basket:
            self.basket.append(clothes)
        else:
            print("Sorry... your item was not found")

        go = str(input("would you like to go back to homepage"))

        if go.lower == "yes":
            self.ask()
        else:
            print ("ok, then bye")

    def total_cost(self):

        total = 0

        for line in self.basket:
            data = line.strip().split(",")
            price = int(data[4])
            total = total + price

        print("Your total cost is:", total)










def greet_someone():
    name = input("What is your name?")

    hometown = input("And where do you live?")
    print("Very nice to meet you, {}!".format(name), f"from {hometown}!")

greet_someone()

def greet_user():
    print("Hi, welcome to my chatbot!")
    print("----------------------------")


def ask_name():
    name = input("What is your name? ")
    print("Nice to meet you,", name)
    print("This is a very good name, I like it.")
    return name


def nick_name():
    nickname = input("Please give me a nickname that I will call you: ")
    return nickname


def morning_greet(nickname):
    print("Good morning,", nickname)


def ask_feeling():
    feeling = input("How are you today? ")
    print("Oh, I see. You're feeling", feeling)
    return feeling


def ask_hobby():
    hobby = input("What's your favourite hobby? ")
    print("That sounds fun!", hobby, "is a great hobby.")
    return hobby


def ask_age():
    age = input("How old are you? ")
    print("Wow,", age, "is a nice age!")
    return age


def give_random_tip():
    tips = [
        "Drink enough water today.",
        "Take a short break if you feel tired.",
        "Learning something new every day feels great!",
        "Keep smiling, it suits you."
    ]
    import random
    tip = random.choice(tips)
    print("Here's a small tip for you:", tip)


def farewell(nickname):
    print("It was nice chatting with you,", nickname)
    print("Have a wonderful day!")


def chatbot():
    greet_user()
    name = ask_name()
    nickname = nick_name()
    morning_greet(nickname)
    ask_age()
    ask_feeling()
    ask_hobby()
    give_random_tip()
    farewell(nickname)


chatbot()

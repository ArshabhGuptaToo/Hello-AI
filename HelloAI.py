name = input()

print("What is your name?")

print(f"Hello, {name}!, how's it going? (good/bad)")

mood = input().lower()
if mood == "good":
    print("That's great to hear!")
elif mood == "bad":
    print("I'm sorry to hear that, hope things get better.")
else:
    print("I see. Sometimes it's hard to put feelings into words.")

print(f"It was nice chatting with you {name}. Goodbye!")
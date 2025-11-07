print("Hello, I am a AI Bot. And what is your name? :")

name = input()

print(f"Nice to meet you, {name}")
print("How are you feeling today? (Good/Bad) :")

mood = input().lower()

if mood == "good":
    print("Im glad to hear that")
elif mood == "bad":
    print("Im sorry to hear that, hope things get better soon")
else:
    print("I see sometimes its hard to put feelings into words")

print(f"It was nice chatting to you {name}. Goodbye")

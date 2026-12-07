import datetime

name = input("What's Your Name? ")

present = datetime.datetime.now().hour

if 6 <= present < 12:
    print("Good Morning", name)

elif 12 <= present < 17:
    print("Good Afternoon", name)

elif 17 <= present < 21:
    print("Good Evening", name)

else:
    print("Good Night", name)

print("HELLO", name)

print("Welcome To PATHAK (Rule Based Chatbot)")
print("Ask basic questions")
print("Type BYE to exit")

responses = {
    "hello": "Hi!",
    "how are you": "I am fine",
    "who are you": "I am a chatbot",
    "what is your name": "My name is PATHAK",
    "your name": "I am PATHAK",
    "what can you do": "I can answer basic questions",
    "thank you": "You're welcome!",
    "bye": "Goodbye!",
    "done": "Goodbye!"
}

def botreply(userques):
    userques = userques.lower()

    for i in responses:
        if i in userques:
            return responses[i]

    return "Sorry, I don't understand that yet."

while True:

    user = input("You: ")

    if user.lower().strip() in ["bye", "done"]:
        print("PATHAK: Goodbye", name)
        break

    reply = botreply(user)

    print("PATHAK:", reply)
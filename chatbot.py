from google import genai
client = genai.Client(api_key="AQ.Ab8RN6LCsKIJ__qYbFKlFiWnBFug-XazzH0XRothgRA_783MPg")

chat=client.chats.create(model="gemini-3.5-flash-lite")

while True:
    user_input=input("YOU:\t")

    if user_input.lower()=="exit":
        break

    reply=chat.send_message(user_input)
    print("BOT:\t", reply.text)
    
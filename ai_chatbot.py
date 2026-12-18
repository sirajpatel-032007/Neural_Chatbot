# from google import genai

# client = genai.Client()   # reads GEMINI_API_KEY
# previous_id = None

# print("Bot: Ask me anything. Type 'quit' to exit.")
# while True:
#     msg = input("You: ").strip()
#     if msg.lower() == "quit":
#         break
#     if not msg:
#         continue
#     try:
#         reply = client.interactions.create(
#             model="gemini-3.8-flash",
#             input=msg,
#             previous_interaction_id=previous_id,  # remembers the chat
#         )
#         previous_id = reply.id
#         print("Bot:", reply.output_text)
#     except Exception as e:
#         print("Bot: Something went wrong:", e)

######################################################################################################
import ollama

messages = []
print("Bot: Ask me anything. Type 'quit' to exit.")

while True:
    msg = input("You: ").strip()
    if msg.lower() == "quit":
        break
    if not msg:
        continue
    messages.append({"role": "user", "content": msg})
    reply = ollama.chat(model="llama3.2:1b", messages=messages)
    answer = reply["message"]["content"]
    messages.append({"role": "assistant", "content": answer})
    print("\nBot:", answer)
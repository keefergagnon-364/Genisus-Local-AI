from agents.gemini_agent import GeminiAgent


gemini = GeminiAgent()

chat = gemini.new_chat()

print(chat.ask("Say hello."))

print()

print(chat.ask("What did I just ask you?"))

print()

print(chat.history)

chat.close()
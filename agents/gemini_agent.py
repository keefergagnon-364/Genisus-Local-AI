from browser.ai_studio import AIStudio
from agents.conversation import Conversation


class GeminiAgent:

    def new_chat(self):

        studio = AIStudio()

        studio.new_chat()

        return Conversation(studio)
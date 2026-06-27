from browser.ai_studio import AIStudio
import time


class GeminiAgent:

    def ask(self, prompt):

        studio = AIStudio()

        studio.type_prompt(prompt)

        studio.submit()

        time.sleep(8)

        answer = studio.read_response()

        studio.close()

        return answer
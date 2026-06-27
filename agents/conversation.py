class Conversation:

    def __init__(self, studio):

        self.studio = studio

        self.history = []

    def ask(self, prompt):

        self.history.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        self.studio.type_prompt(prompt)

        self.studio.submit()

        self.studio.wait_for_response()

        answer = self.studio.read_response()

        self.history.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        return answer

    def close(self):

        self.studio.close()
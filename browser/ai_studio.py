from browser.browser_manager import BrowserManager
from browser.selectors import *

import time


class AIStudio:

    def __init__(self):

        self.browser = BrowserManager()

        self.browser.connect()

        self.page = self.browser.get_page()

    def type_prompt(self, prompt):

        box = self.page.locator(PROMPT_BOX)

        box.fill(prompt)

    def submit(self):

        self.page.keyboard.press("Control+Enter")

    def wait_for_response(self, timeout=120):

        responses = self.page.locator(RESPONSE)

        previous = ""

        unchanged = 0

        start = time.time()

        while True:

            current = responses.last.inner_text()

            if current != previous:

                previous = current
                unchanged = 0

            else:

                unchanged += 1

            if unchanged >= 4:
                break

            if time.time() - start > timeout:
                raise TimeoutError("Gemini took too long to respond.")

            time.sleep(0.5)


    def read_response(self):

        responses = self.page.locator(RESPONSE)

        return responses.last.inner_text()

    def close(self):

        self.browser.disconnect()


    def new_chat(self):

         self.page.goto("https://aistudio.google.com")

         self.page.wait_for_load_state("networkidle")

         self.page.locator(PROMPT_BOX).wait_for(state="visible")
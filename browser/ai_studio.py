from browser.browser_manager import BrowserManager
from browser.selectors import *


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

    def read_response(self):

        responses = self.page.locator(RESPONSE)

        return responses.last.inner_text()

    def close(self):

        self.browser.disconnect()
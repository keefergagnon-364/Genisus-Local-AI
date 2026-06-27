from playwright.sync_api import sync_playwright


class BrowserManager:

    def __init__(self):
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None

    def connect(self):

        self.playwright = sync_playwright().start()

        self.browser = self.playwright.chromium.connect_over_cdp(
            "http://localhost:9222"
        )

        self.context = self.browser.contexts[0]

        self.page = self.context.pages[-1]

    def get_page(self):
        return self.page

    def disconnect(self):
        self.browser.close()
        self.playwright.stop()
from playwright.sync_api import sync_playwright

def launch_browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False
        )

        page = browser.new_page()

        page.goto("https://www.google.com")

        input("Press Enter to close the browser...")

        browser.close()


if __name__ == "__main__":
    launch_browser()
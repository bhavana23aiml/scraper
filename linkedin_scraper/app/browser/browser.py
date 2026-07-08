from playwright.sync_api import sync_playwright
import os


class BrowserManager:

    def __init__(self):
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None

    def start(self):

        self.playwright = sync_playwright().start()

        profile_dir = os.path.abspath(
            os.path.join("storage", "browser_profile")
        )

        os.makedirs(profile_dir, exist_ok=True)

        self.context = self.playwright.chromium.launch_persistent_context(
            user_data_dir=profile_dir,
            headless=False,
            accept_downloads=True,
            no_viewport=True,
            args=[
                "--start-maximized",
                "--disable-blink-features=AutomationControlled",
                "--disable-infobars"
            ]
        )

        if self.context.pages:
            self.page = self.context.pages[0]
        else:
            self.page = self.context.new_page()

        self.page.set_default_timeout(120000)
        self.page.set_default_navigation_timeout(120000)

        self.page.bring_to_front()

        return self.page

    def close(self):

        try:
            if self.context:
                self.context.close()
        except:
            pass

        try:
            if self.playwright:
                self.playwright.stop()
        except:
            pass
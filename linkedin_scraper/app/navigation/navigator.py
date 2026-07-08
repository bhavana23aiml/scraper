class LinkedInNavigator:

    def __init__(self, page):
        self.page = page

    def open_profile(self, url):

        if not url.startswith("http"):
            url = "https://" + url

        print(f"\nOpening\n{url}")

        self.page.goto(
            url,
            wait_until="networkidle",
            timeout=120000
        )

        self.page.wait_for_timeout(5000)
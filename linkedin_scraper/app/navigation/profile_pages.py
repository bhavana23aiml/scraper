class ProfilePages:

    def __init__(self, page):
        self.page = page

    def open_experience(self, profile_url):

        url = profile_url.rstrip("/") + "/details/experience/"

        print("\nOpening Experience Page...")
        print(url)

        self.page.goto(
            url,
            wait_until="domcontentloaded",
            timeout=60000
        )

        self.page.wait_for_timeout(5000)
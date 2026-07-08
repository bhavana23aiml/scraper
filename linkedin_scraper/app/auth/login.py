import os

class LinkedInLogin:

    def __init__(self, page):
        self.page = page

    def login(self):

        storage = "storage/linkedin_state.json"

        if os.path.exists(storage):
            print("Already Logged In.")
            return

        print("\nLOGIN TO LINKEDIN\n")

        self.page.goto(
            "https://www.linkedin.com/login"
        )

        input("Login manually and press ENTER here once you see your LinkedIn home page...")

        print("Login Complete.")
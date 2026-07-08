from playwright.sync_api import TimeoutError


class ExpandManager:

    def __init__(self, page):
        self.page = page

    def expand_all(self):

        print("\nExpanding all sections...\n")

        button_texts = [
            "See more",
            "see more",
            "Show more",
            "Show all",
            "Show all experiences",
            "Show all skills",
            "Show all projects",
            "Show all certifications",
            "Show all education"
        ]

        total_clicked = 0

        for text in button_texts:

            try:
                buttons = self.page.get_by_role("button", name=text)

                count = buttons.count()

                for i in range(count):
                    try:
                        buttons.nth(i).click(timeout=2000)
                        self.page.wait_for_timeout(500)
                        total_clicked += 1
                    except Exception:
                        pass

            except TimeoutError:
                pass

        print(f"Expanded {total_clicked} buttons.")
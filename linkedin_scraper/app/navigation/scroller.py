import time


class PageScroller:

    def __init__(self, page):
        self.page = page

    def scroll_to_bottom(self):

        print("Scrolling...")

        previous_height = 0

        while True:

            current_height = self.page.evaluate(
                "document.body.scrollHeight"
            )

            self.page.evaluate(
                "window.scrollTo(0, document.body.scrollHeight)"
            )

            time.sleep(2)

            new_height = self.page.evaluate(
                "document.body.scrollHeight"
            )

            if new_height == previous_height:
                break

            previous_height = new_height

        print("Finished Scrolling")
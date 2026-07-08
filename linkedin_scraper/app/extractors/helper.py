from playwright.sync_api import Page


class ExtractorHelper:

    def __init__(self, page: Page):
        self.page = page

    def text(self, selector):
        try:
            return self.page.locator(selector).first.inner_text().strip()
        except Exception:
            return None

    def texts(self, selector):
        try:
            return [
                item.inner_text().strip()
                for item in self.page.locator(selector).all()
            ]
        except Exception:
            return []

    def attribute(self, selector, attribute_name):
        try:
            return self.page.locator(selector).first.get_attribute(attribute_name)
        except Exception:
            return None

    def locator_exists(self, selector):
        try:
            return self.page.locator(selector).count() > 0
        except Exception:
            return False
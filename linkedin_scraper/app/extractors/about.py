class AboutExtractor:

    def __init__(self, page):
        self.page = page

    def extract(self):

        body = self.page.locator("body").inner_text()

        lines = [line.strip() for line in body.split("\n") if line.strip()]

        about_text = []
        capture = False

        stop_sections = {
            "Activity",
            "Experience",
            "Education",
            "Skills",
            "Projects",
            "Licenses & certifications",
            "Recommendations",
            "Interests"
        }

        for line in lines:

            if line == "About":
                capture = True
                continue

            if capture:
                if line in stop_sections:
                    break
                about_text.append(line)

        if about_text:
            return " ".join(about_text)

        return None
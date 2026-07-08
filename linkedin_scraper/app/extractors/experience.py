class ExperienceExtractor:

    def __init__(self, page):
        self.page = page

    def extract(self):

        body = self.page.locator("body").inner_text()

        lines = [line.strip() for line in body.split("\n") if line.strip()]

        experience = []

        capture = False
        current = []

        stop_sections = {
            "Education",
            "Skills",
            "Projects",
            "Licenses & certifications",
            "Recommendations",
            "Interests"
        }

        for line in lines:

            if line == "Experience":
                capture = True
                continue

            if not capture:
                continue

            if line in stop_sections:
                break

            current.append(line)

        if current:
            experience.append({
                "raw_text": current
            })

        return experience
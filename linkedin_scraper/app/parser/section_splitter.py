import re


class SectionSplitter:

    def __init__(self, text):
        self.text = text

    def split(self):

        sections = {}

        headings = [

            "Contact",

            "Summary",

            "Experience",

            "Education",

            "Top Skills",

            "Skills",

            "Licenses & Certifications",

            "Certifications",

            "Projects",

            "Publications",

            "Courses",

            "Languages",

            "Organizations",

            "Volunteer Experience"

        ]

        # Find every heading position
        positions = []

        for heading in headings:

            m = re.search(
                rf"\b{re.escape(heading)}\b",
                self.text
            )

            if m:
                positions.append(
                    (m.start(), heading)
                )

        positions.sort()

        for i in range(len(positions)):

            start, heading = positions[i]

            if i == len(positions) - 1:

                end = len(self.text)

            else:

                end = positions[i + 1][0]

            sections[heading] = self.text[start:end].strip()

        return sections
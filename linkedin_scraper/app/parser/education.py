import re


class EducationParser:

    def __init__(self, text):
        self.text = text

    def parse(self):

        education = []

        # ---------------------------------------
        # Extract Education Section
        # ---------------------------------------

        match = re.search(
            r"Education(.*?)(Skills|Top Skills|Licenses & Certifications|Certifications|Projects|Languages|Organizations|Volunteer Experience|Page \d+ of \d+|$)",
            self.text,
            re.S
        )

        if not match:
            return education

        section = match.group(1)

        # Remove page numbers
        section = re.sub(
            r"Page\s+\d+\s+of\s+\d+",
            "",
            section
        )

        lines = [
            line.strip()
            for line in section.splitlines()
            if line.strip()
        ]

        i = 0

        while i < len(lines):

            institute = lines[i]

            degree = ""
            duration = ""

            if i + 1 < len(lines):
                degree = lines[i + 1]

            if i + 2 < len(lines):
                duration = lines[i + 2]

            education.append({

                "institution": institute,
                "degree": degree,
                "duration": duration

            })

            i += 3

        return education
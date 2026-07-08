import re


class OrganizationsParser:

    def __init__(self, text):
        self.text = text

    def parse(self):

        organizations = []

        match = re.search(
            r"Organizations(.*?)(Volunteer Experience|Projects|Publications|Honors & Awards|Page \d+ of \d+|$)",
            self.text,
            re.S
        )

        if not match:
            return organizations

        section = match.group(1)

        lines = [
            line.strip()
            for line in section.splitlines()
            if line.strip()
        ]

        i = 0

        while i < len(lines):

            organization = lines[i]

            role = ""

            duration = ""

            if i + 1 < len(lines):
                role = lines[i + 1]

            if i + 2 < len(lines):
                duration = lines[i + 2]

            organizations.append({

                "organization": organization,

                "role": role,

                "duration": duration

            })

            i += 3

        return organizations
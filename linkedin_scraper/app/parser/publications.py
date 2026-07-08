import re


class PublicationsParser:

    def __init__(self, text):
        self.text = text

    def parse(self):

        publications = []

        match = re.search(
            r"Publications(.*?)(Projects|Languages|Organizations|Volunteer Experience|Honors & Awards|Courses|Page\s+\d+\s+of\s+\d+|$)",
            self.text,
            re.S
        )

        if not match:
            return publications

        section = match.group(1)

        lines = [
            line.strip()
            for line in section.splitlines()
            if line.strip()
        ]

        i = 0

        while i < len(lines):

            title = lines[i]

            publisher = ""

            date = ""

            if i + 1 < len(lines):
                publisher = lines[i + 1]

            if i + 2 < len(lines):

                if re.search(r"\d{4}", lines[i + 2]):
                    date = lines[i + 2]

            publications.append({

                "title": title,

                "publisher": publisher,

                "date": date

            })

            i += 3

        return publications
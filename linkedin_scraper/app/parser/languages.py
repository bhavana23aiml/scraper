import re


class LanguagesParser:

    def __init__(self, text):
        self.text = text

    def parse(self):

        languages = []

        match = re.search(
            r"Languages(.*?)(Organizations|Volunteer Experience|Projects|Publications|Honors & Awards|Page \d+ of \d+|$)",
            self.text,
            re.S
        )

        if not match:
            return languages

        section = match.group(1)

        for line in section.splitlines():

            line = line.strip()

            if line:
                languages.append(line)

        return languages
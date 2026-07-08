import re


class SkillsParser:

    def __init__(self, text):
        self.text = text

    def parse(self):

        skills = []

        match = re.search(
            r"Top Skills(.*?)(Certifications|Experience|Education|Projects|Languages|Page \d+ of \d+|$)",
            self.text,
            re.S
        )

        if not match:
            return skills

        section = match.group(1)

        for line in section.splitlines():

            line = line.strip()

            if line:
                skills.append(line)

        return skills
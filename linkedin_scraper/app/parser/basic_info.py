import re


class BasicInfoParser:

    def __init__(self, text):
        self.text = text

    def parse(self):

        lines = [
            line.strip()
            for line in self.text.splitlines()
            if line.strip()
        ]

        full_name = ""
        headline = ""
        location = ""

        for i, line in enumerate(lines):

            if line == "Contact":
                continue

            if (
                len(line.split()) >= 2
                and line.replace(" ", "").isalpha()
            ):
                full_name = line

                if i + 1 < len(lines):
                    headline = lines[i + 1]

                if i + 2 < len(lines):
                    location = lines[i + 2]

                break

        return {

            "full_name": full_name,

            "headline": headline,

            "location": location

        }
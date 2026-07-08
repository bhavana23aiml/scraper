import re


class SummaryParser:

    def __init__(self, text):
        self.text = text

    def parse(self):

        summary = ""

        pattern = re.search(
            r"Summary(.*?)Experience",
            self.text,
            re.S
        )

        if pattern:
            summary = pattern.group(1).strip()

        return summary
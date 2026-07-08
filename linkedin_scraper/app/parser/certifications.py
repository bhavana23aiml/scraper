import re


class CertificationParser:

    def __init__(self, text):
        self.text = text

    def parse(self):

        certs = []

        match = re.search(
            r"Certifications(.*?)(Experience|Education|Projects|Languages|Page \d+ of \d+|$)",
            self.text,
            re.S
        )

        if not match:

            match = re.search(
                r"Licenses & Certifications(.*?)(Experience|Education|Projects|Languages|Page \d+ of \d+|$)",
                self.text,
                re.S
            )

        if not match:
            return certs

        section = match.group(1)

        for line in section.splitlines():

            line = line.strip()

            if line:
                certs.append(line)

        return certs
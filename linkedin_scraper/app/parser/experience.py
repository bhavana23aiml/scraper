import re


class ExperienceParser:

    def __init__(self, text):
        self.text = text

    def parse(self):

        experiences = []

        # ---------------------------------------
        # Extract Experience Section
        # ---------------------------------------

        match = re.search(
            r"Experience(.*?)(Education|Licenses & Certifications|Certifications|Skills|Top Skills|Projects|Languages|Page \d+ of \d+|$)",
            self.text,
            re.S
        )

        if not match:
            return experiences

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

        # ---------------------------------------
        # Date Pattern
        # ---------------------------------------

        date_pattern = re.compile(
            r"(January|February|March|April|May|June|July|August|September|October|November|December).*"
        )

        i = 0

        while i < len(lines):

            company = lines[i]

            designation = ""
            duration = ""
            location = ""
            description = []

            # ---------------------------------------
            # Designation
            # ---------------------------------------

            if i + 1 < len(lines):
                designation = lines[i + 1]

            # ---------------------------------------
            # Duration
            # ---------------------------------------

            j = i + 2

            while j < len(lines):

                if date_pattern.match(lines[j]):

                    duration = lines[j]

                    j += 1

                    break

                j += 1

            # ---------------------------------------
            # Location
            # ---------------------------------------

            if j < len(lines):

                if (
                    "India" in lines[j]
                    or "," in lines[j]
                ):
                    location = lines[j]
                    j += 1

            # ---------------------------------------
            # Description
            # ---------------------------------------

            while j < len(lines):

                if date_pattern.match(lines[j]):
                    break

                if len(lines[j].split()) <= 3:
                    break

                description.append(lines[j])

                j += 1

            experiences.append({

                "company": company,

                "designation": designation,

                "duration": duration,

                "location": location,

                "description": " ".join(description)

            })

            i = j

        return experiences
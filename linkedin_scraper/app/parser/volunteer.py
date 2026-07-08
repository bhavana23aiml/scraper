import re


class VolunteerParser:

    def __init__(self, text):
        self.text = text

    def parse(self):

        volunteers = []

        match = re.search(
            r"Volunteer Experience(.*?)(Organizations|Projects|Publications|Languages|Courses|Honors & Awards|Page\s+\d+\s+of\s+\d+|$)",
            self.text,
            re.S
        )

        if not match:
            return volunteers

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

            organization = lines[i]

            role = ""
            duration = ""
            location = ""
            description = []

            if i + 1 < len(lines):
                role = lines[i + 1]

            if i + 2 < len(lines):
                duration = lines[i + 2]

            if i + 3 < len(lines):

                if "," in lines[i + 3] or "India" in lines[i + 3]:
                    location = lines[i + 3]
                    i += 1

            j = i + 3

            while j < len(lines):

                if re.match(
                    r"^[A-Z].*",
                    lines[j]
                ) and len(lines[j].split()) <= 4:
                    break

                description.append(lines[j])

                j += 1

            volunteers.append({

                "organization": organization,

                "role": role,

                "duration": duration,

                "location": location,

                "description": " ".join(description)

            })

            i = j

        return volunteers
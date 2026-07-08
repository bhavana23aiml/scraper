import re


class ProjectsParser:

    def __init__(self, text):
        self.text = text

    def parse(self):

        projects = []

        match = re.search(
            r"Projects(.*?)(Publications|Languages|Organizations|Volunteer Experience|Honors & Awards|Courses|Page\s+\d+\s+of\s+\d+|$)",
            self.text,
            re.S
        )

        if not match:
            return projects

        section = match.group(1)

        lines = [
            line.strip()
            for line in section.splitlines()
            if line.strip()
        ]

        i = 0

        while i < len(lines):

            project = lines[i]

            duration = ""
            description = []

            if i + 1 < len(lines):

                if re.search(r"\d{4}", lines[i + 1]):
                    duration = lines[i + 1]
                    i += 1

            j = i + 1

            while j < len(lines):

                if len(lines[j]) < 3:
                    break

                if lines[j] in [
                    "Publications",
                    "Languages",
                    "Organizations",
                    "Courses",
                    "Volunteer Experience",
                    "Honors & Awards"
                ]:
                    break

                description.append(lines[j])

                j += 1

            projects.append({

                "project": project,

                "duration": duration,

                "description": " ".join(description)

            })

            i = j

        return projects
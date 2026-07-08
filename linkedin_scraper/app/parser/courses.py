import re


class CoursesParser:

    def __init__(self, text):
        self.text = text

    def parse(self):

        courses = []

        match = re.search(
            r"Courses(.*?)(Languages|Organizations|Projects|Volunteer Experience|Publications|Honors & Awards|Page \d+ of \d+|$)",
            self.text,
            re.S
        )

        if not match:
            return courses

        section = match.group(1)

        for line in section.splitlines():

            line = line.strip()

            if line:
                courses.append(line)

        return courses
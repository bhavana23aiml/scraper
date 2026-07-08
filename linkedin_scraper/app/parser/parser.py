from app.parser.basic_info import BasicInfoParser
from app.parser.contact import ContactParser
from app.parser.summary import SummaryParser
from app.parser.experience import ExperienceParser
from app.parser.education import EducationParser
from app.parser.skills import SkillsParser
from app.parser.certifications import CertificationParser
from app.parser.courses import CoursesParser
from linkedin_scraper.app.parser.languages import LanguagesParser
from app.parser.organizations import OrganizationsParser
from app.parser.projects import ProjectsParser
from app.parser.publications import PublicationsParser
from app.parser.volunteer import VolunteerParser
from app.parser.section_splitter import SectionSplitter


class LinkedInParser:

    def __init__(self, text):
        self.text = text

    def parse(self):

        data = {}

        sections = SectionSplitter(
             self.text
             ).split()
        data.update(

    BasicInfoParser(self.text).parse()
)
        SummaryParser(
    sections.get(
        "Summary",
        ""
    )
)
        SummaryParser(
    sections.get(
        "Summary",
        ""
    )
)
        ExperienceParser(
    sections.get(
        "Experience",
        ""
    )
)
        EducationParser(
    sections.get(
        "Education",
        ""
    )
)
        SkillsParser(
    sections.get(
        "Top Skills",
        sections.get("Skills", "")
    )
)
        CertificationParser(
    sections.get(
        "Certifications",
        sections.get(
            "Licenses & Certifications",
            ""
        )
    )
)
        data["projects"] = ProjectsParser(
    sections.get(
        "Projects",
        ""
    )
).parse()

        data["publications"] = PublicationsParser(
    sections.get(
        "Publications",
        ""
    )
).parse()

        data["courses"] = CoursesParser(
    sections.get(
        "Courses",
        ""
    )
).parse()

        data["languages"] = LanguagesParser(
    sections.get(
        "Languages",
        ""
    )
).parse()

        data["organizations"] = OrganizationsParser(
    sections.get(
        "Organizations",
        ""
    )
).parse()

        data["volunteer_experience"] = VolunteerParser(
    sections.get(
        "Volunteer Experience",
        ""
    )
).parse()

        data["contact"] = ContactParser(self.text).parse()

        data["summary"] = SummaryParser(self.text).parse()

        data["experience"] = ExperienceParser(self.text).parse()

        data["education"] = EducationParser(self.text).parse()

        data["top_skills"] = SkillsParser(self.text).parse()

        data["certifications"] = CertificationParser(self.text).parse()
        
        data["courses"] = CoursesParser(self.text).parse()

        data["languages"] = LanguagesParser(self.text).parse()

        data["organizations"] = OrganizationsParser(self.text).parse()

        data["projects"] = ProjectsParser(self.text).parse()

        data["publications"] = PublicationsParser(self.text).parse()

        data["volunteer_experience"] = VolunteerParser(self.text).parse()

        return data
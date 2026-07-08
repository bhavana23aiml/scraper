from app.parser.section_splitter import SectionSplitter

from app.parser.basic_info import BasicInfoParser
from app.parser.contact import ContactParser
from app.parser.summary import SummaryParser
from app.parser.experience import ExperienceParser
from app.parser.education import EducationParser
from app.parser.skills import SkillsParser
from app.parser.certifications import CertificationParser
from app.parser.projects import ProjectsParser
from app.parser.publications import PublicationsParser
from app.parser.courses import CoursesParser
from app.parser.languages import LanguagesParser
from app.parser.organizations import OrganizationsParser
from app.parser.volunteer import VolunteerParser


class LinkedInParser:

    def __init__(self, text):
        self.text = text

    def parse(self):

        sections = SectionSplitter(self.text).split()

        profile = {}

        # Basic Info
        profile.update(
            BasicInfoParser(self.text).parse()
        )

        # Contact
        profile["contact"] = ContactParser(
            sections.get("Contact", "")
        ).parse()

        # Summary
        profile["summary"] = SummaryParser(
            sections.get("Summary", "")
        ).parse()

        # Experience
        profile["experience"] = ExperienceParser(
            sections.get("Experience", "")
        ).parse()

        # Education
        profile["education"] = EducationParser(
            sections.get("Education", "")
        ).parse()

        # Skills
        profile["top_skills"] = SkillsParser(
            sections.get(
                "Top Skills",
                sections.get("Skills", "")
            )
        ).parse()

        # Certifications
        profile["certifications"] = CertificationParser(
            sections.get(
                "Certifications",
                sections.get(
                    "Licenses & Certifications",
                    ""
                )
            )
        ).parse()

        # Projects
        profile["projects"] = ProjectsParser(
            sections.get("Projects", "")
        ).parse()

        # Publications
        profile["publications"] = PublicationsParser(
            sections.get("Publications", "")
        ).parse()

        # Courses
        profile["courses"] = CoursesParser(
            sections.get("Courses", "")
        ).parse()

        # Languages
        profile["languages"] = LanguagesParser(
            sections.get("Languages", "")
        ).parse()

        # Organizations
        profile["organizations"] = OrganizationsParser(
            sections.get("Organizations", "")
        ).parse()

        # Volunteer
        profile["volunteer_experience"] = VolunteerParser(
            sections.get("Volunteer Experience", "")
        ).parse()

        return profile
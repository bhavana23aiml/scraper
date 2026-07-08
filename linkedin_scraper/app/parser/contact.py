import re


class ContactParser:

    def __init__(self, text):
        self.text = text

    def parse(self):

        contact = {
            "linkedin": "",
            "website": "",
            "github": "",
            "email": "",
            "phone": ""
        }

        # LinkedIn URL
        linkedin = re.search(
            r"(www\.linkedin\.com/[^\s]+)",
            self.text
        )

        if linkedin:
            contact["linkedin"] = linkedin.group(1)

        # Website / Portfolio
        websites = re.findall(
            r"(https?://[^\s]+|www\.[^\s]+|g\.dev/[^\s]+)",
            self.text
        )

        for site in websites:

            if "linkedin" not in site:
                contact["website"] = site
                break

        # Email
        email = re.search(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            self.text
        )

        if email:
            contact["email"] = email.group()

        # Phone
        phone = re.search(
            r"(\+?\d[\d\s\-]{8,15})",
            self.text
        )

        if phone:
            contact["phone"] = phone.group()

        return contact
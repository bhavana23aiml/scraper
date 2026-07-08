class ProfileExtractor:

    def __init__(self, page):
        self.page = page

    def _text(self, selectors):
        """
        Try multiple selectors and return the first non-empty text.
        """
        for selector in selectors:
            try:
                locator = self.page.locator(selector)

                if locator.count() > 0:
                    text = locator.first.inner_text().strip()

                    if text:
                        return text

            except:
                pass

        return None

    def _attribute(self, selectors, attribute):
        """
        Try multiple selectors and return an attribute.
        """
        for selector in selectors:
            try:
                locator = self.page.locator(selector)

                if locator.count() > 0:
                    value = locator.first.get_attribute(attribute)

                    if value:
                        return value

            except:
                pass

        return None

    def extract(self):

        profile = {}

        # -------------------------
        # Name
        # -------------------------
        profile["full_name"] = self._text([
            "h1",
            ".text-heading-xlarge",
            ".pv-text-details__left-panel h1"
        ])

        # -------------------------
        # Headline
        # -------------------------
        profile["headline"] = self._text([
            ".text-body-medium",
            ".pv-text-details__left-panel .text-body-medium"
        ])

        # -------------------------
        # Location
        # -------------------------
        profile["location"] = self._text([
            ".text-body-small.inline",
            ".pv-text-details__left-panel .text-body-small"
        ])

        # -------------------------
        # Profile Picture
        # -------------------------
        profile["profile_picture"] = self._attribute([
            ".pv-top-card-profile-picture__image",
            ".presence-entity__image img",
            "img.pv-top-card-profile-picture__image"
        ], "src")

        # -------------------------
        # Connections
        # -------------------------
        profile["connections"] = None

        try:
            body = self.page.locator("body").inner_text()

            for line in body.splitlines():

                if "connection" in line.lower():
                    profile["connections"] = line.strip()
                    break

        except:
            pass

        # -------------------------
        # Company & Education
        # -------------------------
        profile["company_education"] = None

        try:

            body = self.page.locator("body").inner_text().splitlines()

            cleaned = []

            for line in body:

                line = line.strip()

                if line:
                    cleaned.append(line)

            if "Contact info" in cleaned:

                idx = cleaned.index("Contact info")

                company = None
                education = None

                if idx + 1 < len(cleaned):
                    company = cleaned[idx + 1]

                if idx + 2 < len(cleaned):
                    education = cleaned[idx + 2]

                if company and education:
                    profile["company_education"] = f"{company} · {education}"

        except:
            pass

        return profile
import json

from app.browser.browser import BrowserManager
from app.downloader.pdf_downloader import PDFDownloader
from app.extractors.pdf_extractor import PDFExtractor
from app.parser.linkedin_parser import LinkedInParser
from app.exporter.exporter import Exporter


def main():

    print("=" * 60)
    print("      LinkedIn PDF Profile Scraper")
    print("=" * 60)

    browser = BrowserManager()
    page = browser.start()

    profile_url = input("\nEnter LinkedIn Profile URL : ").strip()

    if not profile_url.startswith("http"):
        print("❌ Invalid URL")
        browser.close()
        return

    try:

        # -----------------------------
        # Download PDF
        # -----------------------------
        downloader = PDFDownloader(page)

        pdf_path = downloader.download(profile_url)

        if pdf_path is None:
            print("❌ PDF download failed.")
            browser.close()
            return

        print("\n✅ PDF Downloaded Successfully")
        print(pdf_path)

        # -----------------------------
        # Extract text from PDF
        # -----------------------------
        extractor = PDFExtractor(pdf_path)

        text = extractor.extract()

        # -----------------------------
        # Parse LinkedIn Profile
        # -----------------------------
        parser = LinkedInParser(text)

        profile = parser.parse()

        # -----------------------------
        # Print JSON
        # -----------------------------
        print("\n" + "=" * 60)
        print("PROFILE JSON")
        print("=" * 60)

        print(json.dumps(profile, indent=4, ensure_ascii=False))

        # -----------------------------
        # Export JSON
        # -----------------------------
        name = profile.get("full_name", "profile")

        filename = (
            name.replace(" ", "_")
                .replace("/", "_")
                + ".json"
        )

        Exporter.save_json(profile, filename)

        print("\n✅ JSON Exported Successfully")

    except Exception as e:

        print("\n❌ ERROR")
        print(e)

        Exporter.save_log(str(e))

    finally:

        input("\nPress ENTER to close browser...")

        browser.close()


if __name__ == "__main__":
    main()
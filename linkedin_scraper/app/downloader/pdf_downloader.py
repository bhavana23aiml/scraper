import os
from playwright.sync_api import TimeoutError

class PDFDownloader:
    def __init__(self, page):
        self.page = page

    def download(self, profile_url):
        try:
            print("\nOpening LinkedIn Profile...\n")

            self.page.goto(
                profile_url,
                wait_until="domcontentloaded",
                timeout=60000
            )

            self.page.wait_for_timeout(8000)

            input(
                "\nIf profile is completely loaded, press ENTER..."
            )

            os.makedirs("downloads", exist_ok=True)

            # ------------------------------------
            # Save HTML
            # ------------------------------------
            with open(
                "downloads/linkedin_page.html",
                "w",
                encoding="utf-8"
            ) as f:
                f.write(self.page.content())

            print("✅ HTML saved.")

            # ------------------------------------
            # Save Screenshot
            # ------------------------------------
            self.page.screenshot(
                path="downloads/profile.png",
                full_page=True
            )

            print("✅ Screenshot saved.")

            # ------------------------------------
            # Debug Page
            # ------------------------------------
            print("\nTITLE :", self.page.title())
            print("URL   :", self.page.url)

            # ------------------------------------
            # Print ALL buttons
            # ------------------------------------
            print("\n========== BUTTONS ==========\n")

            buttons = self.page.locator("button")

            total = buttons.count()

            print("Total Buttons :", total)

            for i in range(total):
                try:
                    btn = buttons.nth(i)
                    txt = btn.inner_text().strip()
                    aria = btn.get_attribute("aria-label")
                    print(
                        f"{i} | TEXT = {txt} | ARIA = {aria}"
                    )
                except:
                    pass

            print("\n=============================\n")

            # ------------------------------------
            # Find More Button
            # ------------------------------------

            selectors = [
                "button:has-text('More')",
                "button[aria-label*='More']",
                "button[aria-label*='more']",
                "button"
            ]

            more = None

            for selector in selectors:
                print("\nTrying :", selector)
                loc = self.page.locator(selector)
                print("Found :", loc.count())

                for i in range(loc.count()):
                    try:
                        btn = loc.nth(i)
                        txt = btn.inner_text().strip()
                        aria = btn.get_attribute("aria-label")
                        print(i, txt, aria)

                        if (
                            "More" in txt
                            or
                            (aria and "More" in aria)
                            or
                            (aria and "more" in aria)
                        ):
                            more = btn
                            break
                    except:
                        pass

                if more:
                    break

            if more is None:
                print("\n❌ More button not found.")
                return None

            print("\n✅ More button found.")
            more.click()

            self.page.wait_for_timeout(3000)
            print("\n===== MENU HTML =====\n")
            menus = self.page.locator('[role="menu"]')
            print("Menus:", menus.count())
            if menus.count() > 0:
                print(menus.first.inner_html())
                print("\n=====================\n")
                print("\n===== MENU LINKS =====")
                items = self.page.locator("[role='menuitem']")
                print("Menu Items:", items.count())
                for i in range(items.count()):
                    try:
                        print(i, items.nth(i).inner_text())
                    except Exception:
                        pass
            self.page.screenshot(
                path="downloads/menu.png",
                full_page=True
            )

            print("✅ Menu screenshot saved.")

            # ------------------------------------
            # Print menu text
            # ------------------------------------

            print("\n========== MENU ==========\n")
            print(
                self.page.locator("body").inner_text()
            )

            print("\n==========================\n")
            print("\nSearching Save to PDF...")

            # Wait for the menu to fully render
            self.page.wait_for_timeout(2000)

            save_pdf = self.page.get_by_text(
                "Save to PDF",
                exact=True
            )

            save_pdf.wait_for(timeout=10000)

            print("✅ Save to PDF found")

            with self.page.expect_download() as download_info:
                save_pdf.click()

            download = download_info.value

            pdf_path = os.path.join(
                "downloads",
                download.suggested_filename
            )

            download.save_as(pdf_path)

            print("\n✅ PDF Downloaded Successfully")
            print(pdf_path)
            return pdf_path

        except Exception as e:
            print(f"❌ Error: {e}")
            return None

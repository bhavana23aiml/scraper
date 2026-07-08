from app.browser.browser import BrowserManager

browser = BrowserManager()
page = browser.start()

page.goto(
    "https://www.linkedin.com/in/bhavana-m-a164842bb/",
    wait_until="networkidle"
)

# Wait for everything to load
page.wait_for_timeout(5000)

input("When the profile is fully loaded, press ENTER...")

print("\n==================== PAGE TITLE ====================\n")
print(page.title())

print("\n==================== CURRENT URL ====================\n")
print(page.url)

print("\n==================== TEXT SAMPLE ====================\n")

body_text = page.locator("body").inner_text()

print(body_text[:5000])

print("\n=====================================================\n")

# Save HTML for inspection
with open("page.html", "w", encoding="utf-8") as f:
    f.write(page.content())

print("✅ page.html saved successfully.")

input("\nPress ENTER to exit...")

browser.close()
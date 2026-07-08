import os


class HtmlExporter:

    @staticmethod
    def save(page):

        html = page.content()

        folder = "storage/html"

        os.makedirs(folder, exist_ok=True)

        path = os.path.join(folder, "profile.html")

        with open(path, "w", encoding="utf-8") as f:
            f.write(html)

        print(f"\nHTML Saved -> {path}")
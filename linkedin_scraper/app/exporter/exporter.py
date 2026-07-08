import os
import json


class Exporter:

    @staticmethod
    def save_json(profile, filename="profile.json"):

        os.makedirs("output", exist_ok=True)

        output_path = os.path.join("output", filename)

        with open(
            output_path,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                profile,
                f,
                indent=4,
                ensure_ascii=False
            )

        print("\n" + "=" * 60)
        print("✅ JSON Exported Successfully")
        print(output_path)
        print("=" * 60)

        return output_path
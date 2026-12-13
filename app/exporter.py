
import csv
import json


def export_to_csv(posts, filename):

    with open(filename, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=["id", "userId", "title", "body"]
        )

        writer.writeheader()

        for post in posts:
            writer.writerow(post.model_dump())

    print(f"CSV exported successfully: {filename}")


def export_to_json(posts, filename):

    data = [
        post.model_dump()
        for post in posts
    ]

    with open(filename, "w", encoding="utf-8") as file:

        json.dump(data, file, indent=4)

    print(f"JSON exported successfully: {filename}")


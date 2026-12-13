
import json
import csv

from app.models import Post
from app.exporter import export_to_csv, export_to_json


def create_post():

    return Post(
        userId=1,
        id=1,
        title="Learning Python",
        body="Learning API development"
    )


def test_csv_export(tmp_path):

    post = create_post()

    file_path = tmp_path / "posts.csv"

    export_to_csv([post], str(file_path))

    assert file_path.exists()

    with open(file_path, newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)
        rows = list(reader)

    assert len(rows) == 1
    assert rows[0]["title"] == "Learning Python"


def test_json_export(tmp_path):

    post = create_post()

    file_path = tmp_path / "posts.json"

    export_to_json([post], str(file_path))

    assert file_path.exists()

    with open(file_path, encoding="utf-8") as file:

        data = json.load(file)

    assert len(data) == 1
    assert data[0]["id"] == 1
    assert data[0]["title"] == "Learning Python"



import pytest

from app.models import Post
from pydantic import ValidationError


def test_post_creation():

    data = {
        "userId": 1,
        "id": 1,
        "title": "Learning Python",
        "body": "Learning API development"
    }

    post = Post.model_validate(data)

    assert post.id == 1
    assert post.userId == 1
    assert post.title == "Learning Python"


def test_invalid_post():

    data = {
        "userId": "invalid",
        "id": "invalid",
        "title": "Learning Python",
        "body": "Learning APIs"
    }

    with pytest.raises(ValidationError):
        Post.model_validate(data)


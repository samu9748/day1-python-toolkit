import pytest
from toolkit.crud import Repository
from toolkit.decorators import cache, handle_errors
from toolkit.uploader import validate_and_save, UploadError


def test_crud(tmp_path, monkeypatch):
    monkeypatch.setattr("toolkit.crud.DB_PATH", str(tmp_path / "test.db"))
    repo = Repository("items", {"title": "TEXT"})
    item_id = repo.create(title="Book")
    assert repo.get(item_id)["title"] == "Book"
    repo.update(item_id, title="Updated Book")
    assert repo.get(item_id)["title"] == "Updated Book"
    repo.delete(item_id)
    assert repo.get(item_id) is None


def test_cache_decorator():
    calls = {"n": 0}

    @cache(ttl=60)
    def square(x):
        calls["n"] += 1
        return x * x

    assert square(4) == 16
    assert square(4) == 16
    assert calls["n"] == 1


def test_handle_errors():
    @handle_errors(default="fallback")
    def fail():
        raise ValueError("boom")

    assert fail() == "fallback"


def test_uploader_invalid_ext(tmp_path):
    bad_file = tmp_path / "malware.exe"
    bad_file.write_text("bad")
    with pytest.raises(UploadError):
        validate_and_save(str(bad_file), str(tmp_path / "out"))
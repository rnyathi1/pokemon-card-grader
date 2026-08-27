"""Tests for data discovery and indexing."""

import pytest

from card_grader.data.ingest import IMAGE_SUFFIXES, CardRecord, find_images


@pytest.fixture
def raw_tree(tmp_path):
    """A small raw/ tree with a mix of images and non-images."""
    (tmp_path / "base-set").mkdir()
    for name in ("charizard.jpg", "blastoise.PNG", "notes.txt", ".DS_Store"):
        (tmp_path / "base-set" / name).write_bytes(b"")
    (tmp_path / "loose.jpeg").write_bytes(b"")
    return tmp_path


class TestFindImages:
    def test_finds_images_recursively(self, raw_tree):
        found = {p.name for p in find_images(raw_tree)}
        assert found == {"charizard.jpg", "blastoise.PNG", "loose.jpeg"}

    def test_suffix_match_is_case_insensitive(self, raw_tree):
        assert any(p.name == "blastoise.PNG" for p in find_images(raw_tree))

    def test_skips_non_images(self, raw_tree):
        assert all(p.suffix.lower() in IMAGE_SUFFIXES for p in find_images(raw_tree))

    def test_returns_sorted_paths(self, raw_tree):
        found = find_images(raw_tree)
        assert found == sorted(found)

    def test_empty_dir_returns_empty_list(self, tmp_path):
        assert find_images(tmp_path) == []


class TestCardRecord:
    def test_labels_default_to_none(self, tmp_path):
        record = CardRecord(image_id="abc", path=tmp_path / "abc.jpg")
        assert record.grade is None
        assert record.centering is None

    def test_is_hashable(self, tmp_path):
        record = CardRecord(image_id="abc", path=tmp_path / "abc.jpg")
        assert {record, record} == {record}

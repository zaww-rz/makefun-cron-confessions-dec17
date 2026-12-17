"""Local checks: one line, 1-140 characters, confession voice, punch last."""

from main import ENTRY


def test_one_line_within_limit():
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip()


def test_uses_character_budget():
    assert len(ENTRY) >= 98  # >=70% of the 140-character cap


def test_confession_and_punch_last():
    assert ENTRY.startswith("Sorry,")
    assert "every minute" in ENTRY
    assert "43,200" in ENTRY
    assert ENTRY.endswith("unplugged.")


if __name__ == "__main__":
    test_one_line_within_limit()
    test_uses_character_budget()
    test_confession_and_punch_last()
    print(f"OK: {len(ENTRY)} characters")
    print(ENTRY)

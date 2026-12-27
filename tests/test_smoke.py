"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import querypipe


def test_version_is_set() -> None:
    assert querypipe.__version__

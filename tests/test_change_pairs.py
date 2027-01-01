"""The change pairs of the reader bench (#883)."""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

READERS = Path(__file__).parents[1] / "bench" / "readers"
sys.path.insert(0, str(READERS))
import change_pairs  # noqa: E402

ROWS = list(change_pairs.pairs(change_pairs.load()))


def test_the_set_has_thirty_pairs_of_each_kind() -> None:
    kinds = Counter(pair.kind for pair in ROWS)
    assert kinds == {"recapture": 30, "recapture: scan": 10, "amendment": 30, "move": 30}
    assert len({pair.id for pair in ROWS}) == 100


def test_each_hand_written_result_agrees_with_the_texts() -> None:
    """The printed text of a fact is not in the new edition exactly when the fact is in ``lost``.
    This test reads no PDF, and it runs no part of groundgate."""
    docs = change_pairs.load()["documents"]
    for pair in ROWS:
        new = [" ".join(line.replace("|", " ").split()) for line in pair.lines]
        old = docs[pair.document]["lines"]
        assert (new == [" ".join(x.replace("|", " ").split()) for x in old]) == (
            pair.kind.startswith("recapture")
        )
        if pair.kind == "move":
            assert sorted(pair.lines) == sorted(old)
        gone = []
        for fact, (_, _, at) in docs[pair.document]["facts"].items():
            words = at.replace("[", "").replace("]", "")
            if not any(re.match(re.escape(words) + r"\b", line) for line in new):
                gone.append(fact)
        assert gone == pair.lost, pair.id


def test_each_outcome_has_one_count() -> None:
    pair = change_pairs.Pair("p", "amendment", "fees", "old", [], ["a", "b", "c"])
    report = {"a": ["lost", None], "b": ["moved", None], "c": ["changed_decision", None],
              "d": ["same", None], "e": ["lost", None],
              "f": ["not_checked", "capture"]}  # fmt: skip
    counts, other = change_pairs.count(pair, {"facts": dict.fromkeys("abcdefg"), "report": report})
    assert counts == {
        "pairs": 1, "facts": 7, "admitted": 6, "changed": 3, "changed_right": 1,
        "missed_change": 1, "changed_other": 1, "unchanged": 3, "unchanged_right": 1,
        "false_lost": 1, "unchanged_other": 1,
    }  # fmt: skip
    assert [row["fact"] for row in other] == ["b", "c", "e", "f"]
    assert json.dumps(other)

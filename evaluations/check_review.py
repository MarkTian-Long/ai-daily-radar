"""Optional offline consistency checks for an editorial replay. Python 3.9+.

Use one local ID per distinct decision after merging. A row contains
(ID, verdict, first verified availability via the compared channel).
Only same-window news belongs in initial/final. No network, storage or scoring.
"""

from datetime import datetime
import unittest


def timestamp(value):
    moment = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if moment.utcoffset() is None:
        raise ValueError("An explicit UTC offset is required")
    return moment


def unique(values):
    ids = set(values)
    if len(ids) != len(values) or not all(isinstance(i, str) and i.strip() for i in ids):
        raise ValueError("Use unique, nonempty local IDs")
    return ids


def audit(initial, final, rows, cutoff, *, complete):
    """Return counts for a complete comparison, or None when evidence is partial."""
    if complete is not True or initial is None or final is None or rows is None:
        return None
    before, after = unique(initial), unique(final)
    limit = timestamp(cutoff)
    unique([row[0] for row in rows])
    groups = {k: set() for k in ("keep", "amend", "add", "drop", "research",
                                "skip", "pending", "late", "lookback")}
    for key, action, seen in rows:
        if action not in groups:
            raise ValueError("Unknown verdict")
        when = timestamp(seen) if seen else None
        if action in {"add", "amend", "keep"} and (when is None or when >= limit):
            raise ValueError("Unsupported availability before the cutoff")
        if action == "late" and (when is None or when < limit):
            raise ValueError("Unknown timing is not a confirmed late arrival")
        groups[action].add(key)
    retained = groups["keep"] | groups["amend"]
    if before != retained | groups["drop"] or after != retained | groups["add"]:
        raise ValueError("Verdicts do not match the two editions")
    return {"initial": len(before), "final": len(after), "added": len(groups["add"]),
            "removed": len(groups["drop"]), "amended": len(groups["amend"])}


class ReviewTests(unittest.TestCase):
    earlier = "2026-06-03T00:05:00Z"
    cutoff = "2026-06-03T08:10:00+08:00"

    def check(self, before, after, rows, complete=True):
        return audit(before, after, rows, self.cutoff, complete=complete)

    def test_replacement_and_revision(self):
        t = self.earlier
        rows = [("a", "amend", t), ("b", "drop", None), ("c", "add", t),
                ("d", "late", self.cutoff), ("e", "research", t),
                ("f", "pending", None), ("g", "skip", t), ("h", "lookback", t)]
        self.assertEqual(self.check(["a", "b"], ["a", "c"], rows),
                         dict(initial=2, final=2, added=1, removed=1, amended=1))

    def test_replay_does_not_count_the_same_event_twice(self):
        t = self.earlier
        result = self.check(["price", "feature", "rumor"], ["price", "feature", "migration"],
                            [("price", "amend", t), ("feature", "amend", t),
                             ("rumor", "drop", None), ("migration", "add", t),
                             ("case", "late", self.cutoff), ("test", "research", t),
                             ("claim", "pending", None)])
        self.assertEqual(result, dict(initial=3, final=3, added=1, removed=1, amended=2))
        published = ["price", "feature", "migration"]
        rerun = self.check(published, published, [(key, "keep", t) for key in published])
        self.assertEqual(rerun, dict(initial=3, final=3, added=0, removed=0, amended=0))

    def test_no_adjustment(self):
        self.assertEqual(self.check(["a"], ["a"], [("a", "keep", self.earlier)])["added"], 0)

    def test_unknown_is_not_zero(self):
        self.assertIsNone(self.check([], [], [], complete=False))
        self.assertIsNone(self.check(None, [], []))

    def test_cutoff_and_timezone(self):
        for seen in (None, self.cutoff, "2026-06-03T00:11:00Z", "2026-06-03T08:02:00"):
            with self.subTest(seen=seen), self.assertRaises(ValueError):
                self.check([], ["a"], [("a", "add", seen)])

    def test_unknown_is_not_late(self):
        with self.assertRaises(ValueError):
            self.check([], [], [("a", "late", None)])

    def test_duplicate(self):
        row = ("a", "add", self.earlier)
        with self.assertRaises(ValueError):
            self.check([], ["a"], [row, row])

    def test_revision_is_not_an_addition(self):
        with self.assertRaises(ValueError):
            self.check(["a"], ["a"], [("a", "add", self.earlier)])

    def test_missing_decision(self):
        with self.assertRaises(ValueError):
            self.check(["a"], [], [])

    def test_research_stays_separate(self):
        with self.assertRaises(ValueError):
            self.check([], ["a"], [("a", "research", self.earlier)])


if __name__ == "__main__":
    unittest.main()

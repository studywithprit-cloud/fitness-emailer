import unittest
from unittest.mock import Mock
from main import dispatch


class Delivery(unittest.TestCase):
    def test_batch(self):
        send = Mock(side_effect=[OSError(), None])
        users = [dict(email=x, subscribed=True) for x in
                 ["a@example.org", "A@example.org", "bad", "b@example.org"]]
        users.append(dict(email="c@example.org"))
        counts = dispatch(users, dict(title="Demo", description="Sample"), send)
        self.assertEqual(counts, dict(sent=1, skipped=3, failed=1))
        self.assertEqual(send.call_count, 2)

    def test_invalid_content(self):
        for title in ["", "demo\nextra"]:
            with self.assertRaises(ValueError):
                dispatch([], dict(title=title, description="Sample"), Mock())

    def test_opt_out_overrides_duplicates(self):
        yes = dict(email="a@example.org", subscribed=True)
        for no in [dict(email=" A@example.org ", subscribed=False), dict(yes, unsubscribed=True)]:
            for users in [[yes, no], [no, yes]]:
                send = Mock()
                counts = dispatch(users, dict(title="Demo", description="Sample"), send)
                self.assertEqual(counts["skipped"], 2)
                send.assert_not_called()

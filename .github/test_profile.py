import hashlib
import unittest

from check_profile import check, START, END

PROFILE = f"""Header
{START}
**[Example](https://nineliveszerotrust.com/blog/example/)**<br>
<sub>Dec 5, 2026</sub>

Short summary.
{END}
Footer
""".encode()


class ProfileTests(unittest.TestCase):
    def test_reviewed_change(self):
        changed = PROFILE.replace(b"Short", b"Updated")
        check(PROFILE, changed, hashlib.sha256(changed).hexdigest())
        with self.assertRaises(ValueError):
            check(PROFILE, changed, hashlib.sha256(PROFILE).hexdigest())

    def test_even_reviewed_bytes_must_obey_boundaries(self):
        for old, new in (
            (b"Header", b"Changed"), (b"Footer", b""),
            (b"Short summary.", b""), (b"Short", b"<a>"),
            (b"Short", b"[link](https://example.org)"),
            (b"nineliveszerotrust.com", b"example.org"),
            (b"Example", b"**Extra**"), (b"Short", END.encode()),
        ):
            changed = PROFILE.replace(old, new)
            with self.subTest(old=old, new=new), self.assertRaises(ValueError):
                check(PROFILE, changed, hashlib.sha256(changed).hexdigest())

"""Release publication accepts reviewed squash trees and rejects unreviewed content."""
from pathlib import Path
import subprocess
import tempfile
import unittest

VERIFY = Path(__file__).resolve().parents[1] / "scripts" / "verify-release-tree.sh"


class ReleaseTreeTests(unittest.TestCase):
    def test_squash_merge_preserves_release_authorization(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)

            def git(*args):
                return subprocess.check_output(["git", "-C", work, *args], text=True,
                                               stderr=subprocess.PIPE).strip()

            def verify(tag):
                return subprocess.run(["bash", str(VERIFY), tag, "main"], cwd=work,
                                      capture_output=True, check=False).returncode

            git("init", "-b", "main")
            git("config", "user.email", "fixture@example.invalid")
            git("config", "user.name", "Release Fixture")
            git("commit", "--allow-empty", "-m", "baseline")
            baseline = git("rev-parse", "HEAD")
            git("switch", "-c", "candidate")
            (root / "VERSION").write_text("1.2.3\n")
            git("add", "VERSION")
            git("commit", "-m", "review candidate")
            candidate = git("rev-parse", "HEAD")
            self.assertNotEqual(verify(candidate), 0)
            git("switch", "main")
            git("merge", "--squash", "candidate")
            git("commit", "-m", "approved squash")
            self.assertNotEqual(candidate, git("rev-parse", "HEAD"))
            self.assertEqual(verify(candidate), 0)
            self.assertEqual(verify(baseline), 0)


if __name__ == "__main__":
    unittest.main()

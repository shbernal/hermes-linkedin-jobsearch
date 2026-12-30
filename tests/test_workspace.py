"""Exercise the shipped scripts in a temporary home, without account access."""

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/jobsearch-init/scripts"


class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.ws = self.home / "jobsearch"
        self.config = self.home / "config.yaml"
        shutil.copy(ROOT / "config.yaml", self.config)
        self.env = dict(
            os.environ,
            HOME=str(self.home),
            HERMES_HOME=str(self.home),
            XDG_CONFIG_HOME=str(self.home),
            GIT_CONFIG_GLOBAL=os.devnull,
            GIT_AUTHOR_NAME="Test",
            GIT_COMMITTER_NAME="Test",
            GIT_AUTHOR_EMAIL="test@example.org",
            GIT_COMMITTER_EMAIL="test@example.org",
            UV_CACHE_DIR=subprocess.check_output(["uv", "cache", "dir"], text=True).strip(),
        )

    def command(self, *args, expected=0):
        result = subprocess.run(
            args, check=False, cwd=self.home, env=self.env, text=True, capture_output=True
        )
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout.strip()

    def script(self, name, expected=0):
        return json.loads(self.command("uv", "run", "-q", SCRIPTS / name, expected=expected))

    def git(self, *args):
        return self.command("git", "-C", self.ws, *args)

    def test_refuse_unrelated_directory(self):
        self.ws.mkdir()
        (self.ws / "notes").touch()
        self.assertIn("not empty", self.script("init.py", expected=1)["error"])
        self.assertEqual(os.listdir(self.ws), ["notes"])

    def test_repair_preserves_staged_work(self):
        self.script("init.py")
        self.git("rm", "issues/README.md")
        self.git("commit", "-qm", "Workspace without issues")
        (self.ws / "criteria.md").write_text("Custom criteria")
        self.git("add", "criteria.md")
        (self.ws / "tracks/README.md").unlink()
        report = self.script("preflight.py", expected=1)
        self.assertIn("tracks/README.md", report["problems"][0]["problem"])
        self.assertEqual(self.script("init.py")["added"], ["issues/README.md", "tracks/README.md"])
        self.assertEqual(self.git("show", "--format=", "--name-only"), "issues/README.md")
        (self.ws / "tracks/README.md").unlink()
        self.assertEqual(self.script("init.py")["added"], ["tracks/README.md"])
        self.assertEqual(self.git("diff", "--cached", "--name-only"), "criteria.md")
        self.assertEqual((self.ws / "criteria.md").read_text(), "Custom criteria")
        self.assertEqual(self.script("init.py")["added"], [])
        self.assertEqual(self.script("preflight.py")["problems"], [])

    def test_external_sending_conflict(self):
        self.script("init.py")
        (self.home / "atsfill").mkdir()
        path = self.home / "atsfill/config.toml"
        path.write_text('submit-allowed = ["example"]')
        problems = self.script("preflight.py", expected=1)["problems"]
        self.assertIn("external_forms is off", problems[0]["problem"])
        self.assertEqual(path.read_text(), 'submit-allowed = ["example"]')

    def test_migration(self):
        self.ws.mkdir()
        self.git("init", "-q")
        settings = self.ws / "workspace.yaml"
        settings.write_text(
            "schema_version: 1\nautonomy:\n  easy_apply: off\ncaps:\n  max_sends_per_day: 1\n"
        )
        (self.ws / "companies").mkdir()
        (self.ws / "companies/example.md").touch()
        offers = self.ws / "market/test/offers"
        offers.mkdir(parents=True)
        (offers / "role.md").write_text("---\ncompany: example\nball: company\n---\ncompanies/example.md\n")
        self.script("migrate.py", expected=1)
        self.git("add", ".")
        self.git("commit", "-qm", "Old workspace")
        self.assertEqual(self.script("migrate.py")["settings_without_a_place"], [])
        self.assertIn("linkedin_easy_apply: off", settings.read_text())
        self.assertIn("max_applications_sent_per_day: 1", settings.read_text())
        self.assertTrue((self.ws / "employers/example.md").is_file())
        self.assertEqual(
            (self.ws / "market/test/postings/role.md").read_text(),
            "---\nemployer: example\nball: employer\n---\nemployers/example.md\n",
        )
        self.script("init.py")
        self.assertEqual(self.script("preflight.py")["problems"], [])
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_config_drift(self):
        self.script("init.py")
        self.config.write_text("model: {default: custom}\n")
        report = self.script("preflight.py", expected=1)
        self.assertIn("mcp_servers.linkedin", report["problems"][0]["problem"])
        self.assertEqual(self.config.read_text(), "model: {default: custom}\n")
        self.assertTrue(self.script("sync-config.py")["updated"])
        self.assertIn("custom", self.config.read_text())
        self.assertFalse(self.script("sync-config.py")["updated"])
        self.assertEqual(self.script("preflight.py")["problems"], [])

    def test_resume_sources(self):
        self.script("init.py")
        check = ROOT / "skills/jobsearch-resume/scripts/check-resume.py"
        resume = self.ws / "resumes/test.yaml"
        (self.ws / "profile/about.md").touch()
        resume.write_text("headline: {text: Example, source: about.md}\n")
        self.command("uv", "run", "-q", check, "resumes/test.yaml")
        resume.write_text("headline: {text: Example, source: ../criteria.md}\n")
        self.command("uv", "run", "-q", check, expected=1)

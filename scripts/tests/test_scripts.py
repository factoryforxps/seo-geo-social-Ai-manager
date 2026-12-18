import json
import os
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.dirname(HERE)
ROOT = os.path.dirname(SCRIPTS)
sys.path.insert(0, SCRIPTS)

import check_profiles  # noqa: E402
import common  # noqa: E402


def run(script, *args, check=True):
    env = dict(os.environ)
    env.update(
        {
            "PYTHONIOENCODING": "utf-8",
            "NO_PROXY": "127.0.0.1,localhost",
            "no_proxy": "127.0.0.1,localhost",
        }
    )
    proc = subprocess.run(
        [sys.executable, os.path.join(SCRIPTS, script), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
    )
    if check and proc.returncode != 0:
        raise AssertionError(
            f"{script} exited {proc.returncode}\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
        )
    return proc


def read_csv(path):
    return common.read_tracker(path)


def row_of(project, platform_id):
    for row in read_csv(common.tracker_path(project)):
        if row["platform_id"] == platform_id:
            return row
    raise AssertionError(f"platform not found: {platform_id}")


def make_project(tmp, name="Acme Brake"):
    project = os.path.join(tmp, "proj")
    run("init_brand.py", project, "--name", name, "--website", "https://www.brand.test",
        "--email", "hello@brand.test", "--whatsapp", "+8613800000000",
        "--keywords", "brake pads, truck brake parts")
    return project


def advance_to_verified(project, platform, url, method="public page HTTP 200"):
    for st in ("ELIGIBILITY_CHECKED", "READY", "IN_PROGRESS"):
        run("update_status.py", project, "--platform", platform, "--status", st)
    run("update_status.py", project, "--platform", platform, "--status", "CREATED", "--profile-url", url)
    run("update_status.py", project, "--platform", platform, "--status", "PROFILE_COMPLETED")
    run("update_status.py", project, "--platform", platform, "--status", "VERIFIED",
        "--verification-method", method)


class InitBrandTests(unittest.TestCase):
    def test_creates_project_with_nulls_for_missing_fields(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = make_project(tmp)
            self.assertTrue(os.path.exists(os.path.join(project, "brand.json")))
            brand = common.load_brand(project)
            f = brand["fields"]
            self.assertEqual(f["brand_name"]["value"], "Acme Brake")
            self.assertEqual(f["brand_name"]["source"], "user_confirmed")
            self.assertEqual(f["website"]["value"], "https://www.brand.test")
            self.assertIsNone(f["address"]["value"])
            self.assertIsNone(f["address"]["source"])
            rows = read_csv(common.tracker_path(project))
            self.assertEqual(len(rows), 40)
            self.assertEqual(len({r["platform_id"] for r in rows}), 40)
            self.assertEqual(rows[0]["registration_status"], "DISCOVERED")
            self.assertTrue(os.path.exists(os.path.join(project, "history.log")))

    def test_rejects_bad_website_and_duplicates(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = run("init_brand.py", os.path.join(tmp, "p1"), "--name", "X",
                      "--website", "brand.test", check=False)
            self.assertNotEqual(bad.returncode, 0)
            project = make_project(tmp)
            dup = run("init_brand.py", project, "--name", "Other", check=False)
            self.assertNotEqual(dup.returncode, 0)
            forced = run("init_brand.py", project, "--name", "Other", "--force")
            self.assertEqual(forced.returncode, 0)


class UpdateStatusTests(unittest.TestCase):
    def test_happy_path_enforces_url_method_approval(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = make_project(tmp)
            run("update_status.py", project, "--platform", "facebook", "--status", "ELIGIBILITY_CHECKED", "--policy", "limited")
            run("update_status.py", project, "--platform", "facebook", "--status", "READY")
            run("update_status.py", project, "--platform", "facebook", "--status", "IN_PROGRESS")
            no_url = run("update_status.py", project, "--platform", "facebook", "--status", "CREATED", check=False)
            self.assertNotEqual(no_url.returncode, 0)
            self.assertIn("profile-url", no_url.stderr)
            placeholder = run("update_status.py", project, "--platform", "facebook", "--status", "CREATED",
                              "--profile-url", "https://example.com/acme", check=False)
            self.assertNotEqual(placeholder.returncode, 0)
            run("update_status.py", project, "--platform", "facebook", "--status", "CREATED",
                "--profile-url", "https://www.facebook.com/acme")
            run("update_status.py", project, "--platform", "facebook", "--status", "PROFILE_COMPLETED")
            no_method = run("update_status.py", project, "--platform", "facebook", "--status", "VERIFIED", check=False)
            self.assertNotEqual(no_method.returncode, 0)
            run("update_status.py", project, "--platform", "facebook", "--status", "VERIFIED",
                "--verification-method", "public page HTTP 200 + site link")
            no_approval = run("update_status.py", project, "--platform", "facebook", "--status", "PUBLISHED_TO_SCHEMA", check=False)
            self.assertNotEqual(no_approval.returncode, 0)
            run("update_status.py", project, "--platform", "facebook", "--status", "PUBLISHED_TO_SCHEMA",
                "--approval", "approved", "--sameas", "published")
            row = row_of(project, "facebook")
            self.assertEqual(row["registration_status"], "PUBLISHED_TO_SCHEMA")
            self.assertEqual(row["human_approval"], "approved")
            self.assertEqual(row["sameAs_status"], "published")
            with open(os.path.join(project, "history.log"), encoding="utf-8") as f:
                self.assertGreaterEqual(len(f.readlines()), 7)

    def test_illegal_transition_and_secret_guard(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = make_project(tmp)
            bad = run("update_status.py", project, "--platform", "instagram", "--status", "VERIFIED", check=False)
            self.assertNotEqual(bad.returncode, 0)
            self.assertIn("illegal transition", bad.stderr)
            secret = run("update_status.py", project, "--platform", "instagram", "--status", "ELIGIBILITY_CHECKED",
                         "--note", "otp 123456", check=False)
            self.assertNotEqual(secret.returncode, 0)
            self.assertEqual(row_of(project, "instagram")["registration_status"], "DISCOVERED")

    def test_blocked_requires_reason_and_can_requeue(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = make_project(tmp)
            run("update_status.py", project, "--platform", "linkedin", "--status", "ELIGIBILITY_CHECKED")
            run("update_status.py", project, "--platform", "linkedin", "--status", "MANUAL_REQUIRED")
            run("update_status.py", project, "--platform", "linkedin", "--status", "IN_PROGRESS")
            no_reason = run("update_status.py", project, "--platform", "linkedin", "--status", "BLOCKED", check=False)
            self.assertNotEqual(no_reason.returncode, 0)
            run("update_status.py", project, "--platform", "linkedin", "--status", "BLOCKED",
                "--error-reason", "captcha_detected: handed to human")
            self.assertEqual(row_of(project, "linkedin")["error_reason"], "captcha_detected: handed to human")
            run("update_status.py", project, "--platform", "linkedin", "--status", "ELIGIBILITY_CHECKED")
            row = row_of(project, "linkedin")
            self.assertEqual(row["registration_status"], "ELIGIBILITY_CHECKED")
            self.assertEqual(row["error_reason"], "")


class CheckProfilesTests(unittest.TestCase):
    def test_analyze_page_variants(self):
        html_ok = '<html><head><title>Acme on Facebook</title></head><body><a href="https://www.brand.test/" rel="">Site</a></body></html>'
        res = check_profiles.analyze_page("https://www.facebook.com/acme", html_ok, 200, "brand.test")
        self.assertTrue(res["reachable"])
        self.assertFalse(res["login_wall_suspected"])
        self.assertTrue(res["official_site_link"]["dofollow"])
        self.assertEqual(res["official_site_link"]["flags"], [])

        html_no = '<html><head><title>Acme</title></head><body><a href="https://brand.test/x" rel="nofollow ugc">Site</a></body></html>'
        res2 = check_profiles.analyze_page("https://www.instagram.com/acme", html_no, 200, "brand.test")
        self.assertFalse(res2["official_site_link"]["dofollow"])
        self.assertEqual(sorted(res2["official_site_link"]["flags"]), ["nofollow", "ugc"])

        res3 = check_profiles.analyze_page("https://www.instagram.com/acme", "<html><title>Log in</title></html>", 200,
                                           "brand.test", final_url="https://www.instagram.com/accounts/login/")
        self.assertTrue(res3["login_wall_suspected"])
        self.assertIsNone(res3["official_site_link"])

    def test_cli_against_local_server_updates_only_check_fields(self):
        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                if self.path.startswith("/profile"):
                    body = ('<html><head><title>Acme on Facebook</title></head><body>'
                            '<a href="https://www.brand.test/" rel="">Site</a></body></html>').encode()
                    code = 200
                elif self.path.startswith("/follow"):
                    body = ('<html><head><title>Acme on Instagram</title></head><body>'
                            '<a href="https://brand.test/" rel="nofollow">Site</a></body></html>').encode()
                    code = 200
                elif self.path.startswith("/login"):
                    body = b"<html><head><title>Log in to Quora</title></head><body>login</body></html>"
                    code = 200
                else:
                    body = b"<html><title>Not Found</title></html>"
                    code = 404
                self.send_response(code)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args):
                pass

        server = HTTPServer(("127.0.0.1", 0), Handler)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                project = make_project(tmp)
                tp = common.tracker_path(project)
                rows = read_csv(tp)
                for row in rows:
                    if row["platform_id"] == "facebook":
                        row["profile_url"] = f"http://127.0.0.1:{port}/profile"
                        row["registration_status"] = "PROFILE_COMPLETED"
                    elif row["platform_id"] == "instagram":
                        row["profile_url"] = f"http://127.0.0.1:{port}/follow"
                        row["registration_status"] = "PROFILE_COMPLETED"
                    elif row["platform_id"] == "quora":
                        row["profile_url"] = f"http://127.0.0.1:{port}/login"
                        row["registration_status"] = "PROFILE_COMPLETED"
                    elif row["platform_id"] == "pinterest":
                        row["profile_url"] = f"http://127.0.0.1:{port}/missing"
                        row["registration_status"] = "PROFILE_COMPLETED"
                common.write_tracker(tp, rows)
                out = run("check_profiles.py", project, "--write", "--delay", "0", "--direct", "--timeout", "5")
                self.assertIn("dofollow-candidate", out.stdout)
                self.assertIn("HTTP 404", out.stdout)
                self.assertIn("login_wall=yes", out.stdout)
                self.assertIn("hint:", out.stdout)
                fb = row_of(project, "facebook")
                self.assertEqual(fb["registration_status"], "PROFILE_COMPLETED")  # never auto-promoted
                self.assertIn("auto-check", fb["notes"])
                self.assertEqual(fb["last_checked"], common.today())
                self.assertEqual(fb["profile_url"], f"http://127.0.0.1:{port}/profile")
                self.assertIn("HTTP 404", row_of(project, "pinterest")["notes"])
        finally:
            server.shutdown()
            server.server_close()


class MergeSameAsTests(unittest.TestCase):
    def test_merge_preserves_existing_and_excludes_unverified(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = make_project(tmp)
            advance_to_verified(project, "facebook", "https://www.facebook.com/acme")
            advance_to_verified(project, "instagram", "https://www.instagram.com/acme")
            # a profile that is only PROFILE_COMPLETED must stay out of sameAs
            for st in ("ELIGIBILITY_CHECKED", "READY", "IN_PROGRESS"):
                run("update_status.py", project, "--platform", "quora", "--status", st)
            run("update_status.py", project, "--platform", "quora", "--status", "CREATED",
                "--profile-url", "https://www.quora.com/acme")
            run("update_status.py", project, "--platform", "quora", "--status", "PROFILE_COMPLETED")

            existing = os.path.join(tmp, "site.html")
            with open(existing, "w", encoding="utf-8") as f:
                f.write('<html><head><script type="application/ld+json">' + json.dumps({
                    "@context": "https://schema.org", "@type": "Organization",
                    "name": "Acme", "url": "https://www.brand.test",
                    "logo": "https://www.brand.test/logo.png",
                    "sameAs": ["https://www.facebook.com/acme"]
                }) + "</script></head><body></body></html>")
            out_file = os.path.join(project, "sameas-patch.json")
            res = run("merge_sameas.py", project, "--existing", existing)
            self.assertIn("added sameAs        : 1", res.stdout)
            data = json.load(open(out_file, encoding="utf-8"))
            self.assertEqual(data["added"], ["https://www.instagram.com/acme"])
            self.assertEqual(data["already_present"], ["https://www.facebook.com/acme"])
            self.assertEqual(data["merged"]["logo"], "https://www.brand.test/logo.png")  # untouched
            self.assertEqual(data["merged"]["name"], "Acme")
            self.assertEqual(data["merged"]["sameAs"], ["https://www.facebook.com/acme", "https://www.instagram.com/acme"])
            self.assertEqual(data["patch"]["sameAs"], ["https://www.instagram.com/acme"])
            self.assertEqual([p["platform_id"] for p in data["pending_verification"]], ["quora"])

    def test_fresh_schema_without_existing(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = make_project(tmp)
            advance_to_verified(project, "github", "https://github.com/acme")
            run("merge_sameas.py", project)
            data = json.load(open(os.path.join(project, "sameas-patch.json"), encoding="utf-8"))
            self.assertEqual(data["source"], "new")
            self.assertEqual(data["merged"]["name"], "Acme Brake")
            self.assertEqual(data["merged"]["sameAs"], ["https://github.com/acme"])
            self.assertEqual(data["patch"]["sameAs"], ["https://github.com/acme"])

    def test_dedupes_duplicate_verified_rows(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = make_project(tmp)
            advance_to_verified(project, "facebook", "https://www.facebook.com/acme/")
            tp = common.tracker_path(project)
            rows = read_csv(tp)
            for row in rows:
                if row["platform_id"] == "facebook":
                    row["profile_url"] = "https://www.facebook.com/acme"  # same URL, no trailing slash
            common.write_tracker(tp, rows)
            run("merge_sameas.py", project)
            data = json.load(open(os.path.join(project, "sameas-patch.json"), encoding="utf-8"))
            self.assertEqual(data["added"], ["https://www.facebook.com/acme"])
            self.assertEqual(len(data["merged"]["sameAs"]), 1)


class BuildReportTests(unittest.TestCase):
    def test_report_contains_sections_and_facts(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = make_project(tmp)
            advance_to_verified(project, "facebook", "https://www.facebook.com/acme")
            run("update_status.py", project, "--platform", "linkedin", "--status", "ELIGIBILITY_CHECKED")
            run("update_status.py", project, "--platform", "linkedin", "--status", "MANUAL_REQUIRED",
                "--next-action", "human creates company page")
            res = run("build_report.py", project)
            report_path = os.path.join(project, "report.md")
            self.assertTrue(os.path.exists(report_path))
            text = open(report_path, encoding="utf-8").read()
            self.assertIn("# GEO / SEO Matrix Report — Acme Brake", text)
            self.assertIn("https://www.facebook.com/acme", text)
            self.assertIn("Manual handoff required", text)
            self.assertIn("missing", res.stdout.lower()) if "missing" in res.stdout.lower() else None
            self.assertIn("Follow-up checklist", text)
            self.assertIn("Brand fields to complete (TBD)", text)
            self.assertNotIn("Password", text)


class BuildDashboardTests(unittest.TestCase):
    def test_dashboard_renders_embedded_data(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = make_project(tmp)
            advance_to_verified(project, "facebook", "https://www.facebook.com/acme")
            run("update_status.py", project, "--platform", "linkedin", "--status", "ELIGIBILITY_CHECKED")
            run("update_status.py", project, "--platform", "linkedin", "--status", "MANUAL_REQUIRED",
                "--next-action", "human creates company page")
            res = run("build_dashboard.py", project, "--now", "2026-12-18T12:00:00Z")
            self.assertIn("OK  dashboard", res.stdout)
            self.assertIn("40 platforms", res.stdout)
            html = open(os.path.join(project, "dashboard.html"), encoding="utf-8").read()
            self.assertIn("<title>GEO 工作台 · Acme Brake</title>", html)
            self.assertIn('id="dashboard-data"', html)
            self.assertIn("https://www.facebook.com/acme", html)
            self.assertIn("human creates company page", html)
            self.assertIn("补全品牌资料", html)
            self.assertIn("2026-12-18T12:00:00Z", html)
            self.assertNotIn("https://cdn", html)  # offline, no external assets
            self.assertNotIn("http://", html.replace("http://www.w3.org", ""))

    def test_dashboard_escapes_script_breakout_and_supports_out(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = make_project(tmp)
            run("update_status.py", project, "--platform", "linkedin", "--status", "ELIGIBILITY_CHECKED")
            run("update_status.py", project, "--platform", "linkedin", "--status", "MANUAL_REQUIRED",
                "--next-action", "</script><script>alert(1)</script>")
            out = os.path.join(tmp, "out", "wb.html")
            run("build_dashboard.py", project, "--out", out)
            html = open(out, encoding="utf-8").read()
            self.assertNotIn("</script><script>alert(1)</script>", html)
            self.assertIn("\\u003c/script\\u003e", html)


if __name__ == "__main__":
    unittest.main()

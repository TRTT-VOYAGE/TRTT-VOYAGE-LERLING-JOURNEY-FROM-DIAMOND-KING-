from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class JournalPrivacyContractTests(unittest.TestCase):
    def test_journal_rules_restrict_private_messages_and_secret_exposure(self):
        rules = (ROOT / "JOURNAL-RULES.md").read_text(encoding="utf-8")
        self.assertIn("Do not publish private messages from other people without their consent.", rules)
        self.assertIn("never expose secrets or private repository contents.", rules)

    def test_public_privacy_policy_covers_sensitive_information_categories(self):
        policy = (ROOT / "PRIVACY-AND-SECURITY.md").read_text(encoding="utf-8")
        for required in (
            "Passwords, API keys, access tokens",
            "Private email addresses, phone numbers, home addresses",
            "Sensitive health, financial, legal, family, or identity information",
            "Confidential business information",
        ):
            with self.subTest(required=required):
                self.assertIn(required, policy)

    def test_broad_consent_does_not_override_sensitive_data_safeguards(self):
        policy = (ROOT / "PRIVACY-AND-SECURITY.md").read_text(encoding="utf-8")
        self.assertIn("does not make credentials, sensitive personal data", policy)
        self.assertIn("another person's private information safe to publish", policy)

    def test_correction_process_is_documented(self):
        policy = (ROOT / "PRIVACY-AND-SECURITY.md").read_text(encoding="utf-8")
        self.assertIn("## Corrections", policy)
        self.assertIn("stop further distribution", policy)


if __name__ == "__main__":
    unittest.main()

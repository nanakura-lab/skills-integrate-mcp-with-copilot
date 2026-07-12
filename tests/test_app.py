import unittest

from fastapi.testclient import TestClient

from src.app import app


class ActivityTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_github_skills_activity_is_available_and_signup_works(self):
        response = self.client.get("/activities")
        self.assertEqual(response.status_code, 200)

        activities = response.json()
        self.assertIn("GitHub Skills", activities)

        signup_response = self.client.post(
            "/activities/GitHub Skills/signup?email=test@mergington.edu"
        )
        self.assertEqual(signup_response.status_code, 200)

        updated_response = self.client.get("/activities")
        updated_activities = updated_response.json()
        self.assertIn("test@mergington.edu", updated_activities["GitHub Skills"]["participants"])


if __name__ == "__main__":
    unittest.main()

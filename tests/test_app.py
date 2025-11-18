from flask import Flask, jsonify
import unittest

class RecruitmentSystemTestCase(unittest.TestCase):
    def setUp(self):
        self.app = Flask(__name__)
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def test_home_page(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_job_listing(self):
        response = self.client.get('/jobs')
        self.assertEqual(response.status_code, 200)

    def test_candidate_listing(self):
        response = self.client.get('/candidates')
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
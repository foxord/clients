from django.test import TestCase, Client


class PingTest(TestCase):
    def test_ping_endpoint(self):
        c = Client()
        response = c.get('/ping/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {'status': 'ok'})
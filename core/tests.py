from django.test import TestCase


class SmokeTest(TestCase):
    def test_math(self):
        self.assertEqual(1 + 1, 2)

    def test_django_setup(self):
        from django.conf import settings

        self.assertTrue(settings.configured)

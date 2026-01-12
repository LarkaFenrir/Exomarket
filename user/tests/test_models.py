from django.test import TestCase
from django.contrib.auth import get_user_model

User = get_user_model()


class UserModelTest(TestCase):

    def test_user_creation(self):
        user = User.objects.create_user(
            username='test_user',
            password='1234'
        )
        self.assertEqual(user.username, 'test_user')
        self.assertEqual(user.check_password('1234'))

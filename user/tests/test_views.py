from django.test import TestCase, Client
from django. urls import reverse
from django.contrib.auth import get_user_model

User = get_user_model()

class UserViewsTest(TestCase):

    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username = 'test_user',
            password = '1234',
            email = 'test_user@gmail.com'
        )

        self.home_url = reverse('user:home')
        self.login_url = reverse('user:login')
        self.register_url = reverse('user:register')

    def test_home_view(self):
        response = self.client.get(self.home_url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Welcome')

    def test_login_view_get(self):
        response = self.client.get(self.login_url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<form')

    def test_login_view_post_valid(self):
        response = self.client.post(self.login_url, {
            'username': 'test_user',
            'password': '1234'
        })
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, 'shop')
    
    def test_register_view_get(self):
        response = self.client.get(self.register_url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<form')
    
    def test_register_view_post_valid(self):
        response = self.client.post(self.register_url, {
            'username': 'new_user',
            'password1': 'new_password',
            'password2': 'new_password'
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(username='new_user').exists())
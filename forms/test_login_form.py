from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User

class LoginFormTests(TestCase):
    def setUp(self):
        User.objects.create_user(username='jasontesting@gmail.com', password='Password123!')

    def test_valid_login(self):
        form_data = {
            'username': 'jasontesting@gmail.com',
            'password': 'Password123!',
        }
        response = self.client.post(reverse('login'), data=form_data)
                                            #  sucessful, redirect
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.wsgi_request.user.is_authenticated)
    
    def test_invalid_email(self):
        form_data = {
            'username': 'jasontesting.gmail.com',
            'password': 'Password123',
        }
        response = self.client.post(reverse('login'), data=form_data)
                                            #  unsucessful, reload
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.wsgi_request.user.is_authenticated)

    def test_invalid_password(self):
        form_data = {
            'username': 'jasontesting@gmail.com',
            'password': '!!!!!!!!!!1234567890!!!!!!!!!!',
        }
        response = self.client.post(reverse('login'), data=form_data)
                                            #  unsucessful, reload
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.wsgi_request.user.is_authenticated)

    def test_empty_fields(self):
        form_data = {
            'username': '',
            'password': '',
        }
        response = self.client.post(reverse('login'), data=form_data)
                                            #  unsucessful, reload
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.wsgi_request.user.is_authenticated)

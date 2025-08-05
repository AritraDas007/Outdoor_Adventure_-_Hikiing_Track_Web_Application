from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User

class RegistrationFormTests(TestCase):
    
    def test_valid_register_submission(self):
        form_data = {
            # dict. with valid form data
            'email': 'testemail@gmail.com',
            'password': 'Password123!',
            'confirmPassword': 'Password123!',
        }
        # submit form
        response = self.client.post(reverse('register'), data=form_data)
        self.assertEqual(response.status_code, 302)
        # assert that the user was created
        self.assertTrue(User.objects.filter(email='testemail@gmail.com').exists())

    def test_no_email_register_submission(self):
        form_data = {
            # dict. with no email given
            'email': '',
            'password': 'Password123!',
            'confirmPassword': 'Password123!',
        }
        # submit form
        response = self.client.post(reverse('register'), data=form_data)
        self.assertEqual(response.status_code, 200)
        # assert that the user wasn't created
        self.assertNotEqual(response.status_code, 302)
        # ensure the correct error is displayed
        self.assertContains(response, 'Please enter email.')

    def test_invalid_email_register_submission(self):
        form_data = {
            # dict. with invalid email format
            'email': 'invalidEmail',
            'password': 'Password123!',
            'confirmPassword': 'Password123!',
        }
        # submit form
        response = self.client.post(reverse('register'), data=form_data)
        self.assertEqual(response.status_code, 200)
        # assert that the user wasn't created
        self.assertNotEqual(response.status_code, 302)
        # ensure the correct error is displayed
        self.assertContains(response, 'Invalid email address.')
   
    def test_already_taken_email_register_submission(self):
        User.objects.create_user(username='testemail@gmail.com', email='textemail@gmail.com', password='Password123!')
        form_data = {
            # dict. with already taken email
            'email': 'testemail@gmail.com',
            'password': 'Password123!',
            'confirmPassword': 'Password123!',
        }
        # submit form
        response = self.client.post(reverse('register'), data=form_data)
        self.assertEqual(response.status_code, 200)
        # assert that the user wasn't created
        self.assertNotEqual(response.status_code, 302)
        # ensure the correct error is displayed
        self.assertContains(response, 'Email already in use.')
    
    def test_weak_password_register_submission(self):
        form_data = {
            # dict. with password that is weak
            'email': 'testemail@gmail.com',
            'password': 'weakpassword',
            'confirmPassword': 'weakpassword',
        }
        # submit form
        response = self.client.post(reverse('register'), data=form_data)
        self.assertEqual(response.status_code, 200)
        # assert that the response code is not a redirect
        self.assertNotEqual(response.status_code, 302)
        # ensure the correct error is displayed
        self.assertContains(response, 'Password must be at least 10 characters long, with no spaces and include at least one uppercase letter, one lowercase letter, one number and one special character.')

    def test_unmatching_password_register_submission(self):
        form_data = {
            # dict. with unmatching password
            'email': 'testemail@gmail.com',
            'password': 'Password123!',
            'confirmPassword': 'notthesame',
        }
        # submit form
        response = self.client.post(reverse('register'), data=form_data)
        self.assertEqual(response.status_code, 200)
        # assert that the response code is not a redirect
        self.assertNotEqual(response.status_code, 302)
        # ensure the correct error is displayed
        self.assertContains(response, 'Passwords do not match.')

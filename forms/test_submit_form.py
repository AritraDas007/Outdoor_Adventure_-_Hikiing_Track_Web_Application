from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User

class TrailSubmissionFormTests(TestCase):
    
    def setUp(self):
        User.objects.create_user(username='jasontesting@gmail.com', password='Password123!')
        login = self.client.login(username='jasontesting@gmail.com', password='Password123!')
        self.assertTrue(login) 
        
    def test_invalid_trail_minimum(self):
        form_data = {
            'name': 'Test Name',
            'location': 'Teste Location',
            'gps_coordinates': '',
            'start_point': '',
            'end_point': '',
            'distance': '39.01',
            'elevation_gain': '78.32',
            'difficulty_level': 'Interediate',
            'trail_type': 'Loop',
            'estimated_time': '32.12',
            'trail_conditions': '',
            'accessibility': '',
            'user_notes': '',
            'approval_status': 'ending',
        }

        response = self.client.post(reverse('submission'), data=form_data)
        self.assertEqual(response.status_code, 200)

    def test_empty_trail(self):
        form_data = {
            'name': '',
            'location': '',
            'gps_coordinates': '',
            'start_point': '',
            'end_point': '',
            'distance': '',
            'elevation_gain': '',
            'difficulty_level': '',
            'trail_type': '',
            'estimated_time': '',
            'trail_conditions': '',
            'accessibility': '',
            'user_notes': '',
        }
        response = self.client.post(reverse('submission'), data=form_data)
        self.assertEqual(response.status_code, 200)
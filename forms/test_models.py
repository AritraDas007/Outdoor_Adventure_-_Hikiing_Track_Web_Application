from django.test import TestCase
from django.contrib.auth.models import User
from forms.models import customUser
from trail_pages.models import Trail

# Create your tests here.

class CustomUserModelTests(TestCase):
    def setUp(self):
        user = User.objects.create_user(username='testemail@email.com', email='testemail@email.com', password='Password123!')
        self.custom_user = customUser.objects.create(user=user)

    # field test
    def test_user_email(self):
        user = customUser.objects.get(user__username='testemail@email.com')
        self.assertEqual(user.user.email, 'testemail@email.com')

    # relationship test
    def test_user_is_not_admin(self):
        user = customUser.objects.get(user__username='testemail@email.com')
        self.assertFalse(user.user.is_staff)
        
    def test_custom_user_creation(self):
        self.assertTrue(customUser.objects.filter(user__username='testemail@email.com').exists())


class TrailModelTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.trail = Trail.objects.create(
            name='Bondi to Bronte Coastal Walk',
            location='Sydney',
            gps_coordinates='34.05,-118.25',
            start_point='Bondi Beach',
            end_point='Bronte Beach',
            distance=5.00,
            elevation_gain=50.00,
            difficulty_level='Beginner',
            trail_type='Point-to-Point',
            estimated_time=2.00,
            trail_conditions='Dry, Hilly',
            accessibility='Dog-friendly'
        )

    # field test
    def test_trail_name_field(self):
        self.assertEqual(self.trail.name, 'Bondi to Bronte Coastal Walk')



from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User, Permission
from forms.views import validateemail, customUser

class ViewTests(TestCase):

    # tests for register page
    def test_unauthenticated_register(self):
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "user_registration_form.html")
    def test_authenticated_register(self):
        user = User.objects.create_user(username='testuser', password='testpassword')
        self.client.login(username='testuser', password='testpassword')
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('home'))

    # tests for login page
    def test_unauthenticated_login(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "user_login_form.html")
    def test_authenticated_login(self):
        user = User.objects.create_user(username='testuser', password='testpassword')
        self.client.login(username='testuser', password='testpassword')
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('home'))

    # test for redirection when logging out
    def test_authenticated_logout_redirect(self):
        user = User.objects.create_user(username='testuser', password='testpassword')
        self.client.login(username='testuser', password='testpassword')
        response = self.client.get(reverse('profile'))
        self.assertEqual(response.status_code, 200)
        response = self.client.get(reverse('logout'))
        self.assertRedirects(response, reverse('login'))
        response = self.client.get(reverse('profile'))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('profile')}")
   
    # tests for profile page
    def test_unauthenticated_profile(self):
        response = self.client.get(reverse('profile'))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('profile')}")
    def test_authenticated_profile(self):
        user = User.objects.create_user(username='testuser', password='testpassword')
        self.client.login(username='testuser', password='testpassword')
        response = self.client.get(reverse('profile'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'user_profile_form.html')

    # tests for search filtering page
    def test_unauthenticated_filter(self):
        response = self.client.get(reverse('filter'))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('filter')}")
    def test_authenticated_filter(self):
        user = User.objects.create_user(username='testuser', password='testpassword')
        self.client.login(username='testuser', password='testpassword')
        response = self.client.get(reverse('filter'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'trail_search_filtering_form.html')

    # tests for trail submission page
    def test_unauthenticated_submission(self):
        response = self.client.get(reverse('submission'))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('submission')}")
    def test_authenticated_submission(self):
        user = User.objects.create_user(username='testuser', password='testpassword')
        self.client.login(username='testuser', password='testpassword')
        response = self.client.get(reverse('submission'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'trail_submission_form.html')

    # tests for trail review page
    def test_unauthenticated_review(self):
        response = self.client.get(reverse('review'))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('review')}")
    def test_authenticated_review(self):
        user = User.objects.create_user(username='testuser', password='testpassword')
        self.client.login(username='testuser', password='testpassword')
        response = self.client.get(reverse('review'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'trail_review_rating.html')

    # tests for trail comment page
    def test_unauthenticated_comment(self):
        response = self.client.get(reverse('comments'))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('comments')}")
    def test_authenticated_comment(self):
        user = User.objects.create_user(username='testuser', password='testpassword')
        self.client.login(username='testuser', password='testpassword')
        response = self.client.get(reverse('comments'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'comment_form.html')

    # tests for trail approval admin page
    def test_unauthenticated_trail_approval(self):
        response = self.client.get(reverse('trail-approval'))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('trail-approval')}")
    def test_authenticated_trail_approval(self):
        user = User.objects.create_user(username='adminuser', password='adminpassword')
        permission = Permission.objects.get(codename='view_user')
        user.user_permissions.add(permission)
        self.client.login(username='adminuser', password='adminpassword')
        response = self.client.get(reverse('trail-approval'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'admin_trail_approval_form.html')

    # tests for trail approval admin page
    def test_unauthenticated_user_management(self):
        response = self.client.get(reverse('user-management'))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('user-management')}")
    def test_authenticated_user_management(self):
        user = User.objects.create_user(username='adminuser', password='adminpassword')
        permission = Permission.objects.get(codename='view_user')
        user.user_permissions.add(permission)
        self.client.login(username='adminuser', password='adminpassword')
        response = self.client.get(reverse('user-management'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'user_management_form.html')

    # tests for reported content admin page
    def test_unauthenticated_reported_review(self):
        response = self.client.get(reverse('reported-review'))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('reported-review')}")
    def test_authenticated_reported_review(self):
        user = User.objects.create_user(username='adminuser', password='adminpassword')
        permission = Permission.objects.get(codename='view_user')
        user.user_permissions.add(permission)
        self.client.login(username='adminuser', password='adminpassword')
        response = self.client.get(reverse('reported-review'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'reported_content_review_form.html')

    # test the validate email function in views.py
    def test_valid_email(self):
        result = validateemail("test@example.com")
        self.assertEqual(result, "")
    def test_invalid_email(self):
        result = validateemail("not-an-email")
        self.assertNotEqual(result, "")
        self.assertIn("Enter a valid email", result)
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import logout, get_user_model, authenticate, login
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.contrib.auth.decorators import login_required
from django.db import transaction
from .models import customUser
from django.http import HttpResponse
from populateData import populate_data


# Create your views here.

def home(request):
    populate_data()
    return render(request, 'index.html')

def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    return render(request, 'user_registration_form.html')

def login_page(request):
    if request.user.is_authenticated:
        return redirect('home')
    return render(request, 'user_login_form.html')

def logout_view(request):
    logout(request)
    return redirect('login')

# when an unauthenticated user tries to access a protected page this redirects them to the login page
@login_required(login_url='login')
def profile(request):
    return render(request, 'user_profile_form.html')

@login_required(login_url='login')
def searchfiltering(request):
    return render(request, 'trail_search_filtering_form.html')

@login_required(login_url='login')
def submission(request):
    if request.user.is_staff or request.user.is_superuser:
        messages.error(request, 'Admin cannot submit a trail.')
        return redirect('home')
    return render(request, 'trail_submission_form.html')

@login_required(login_url='login')
def review(request):
    if request.user.is_staff or request.user.is_superuser:
        messages.error(request, 'Admin cannot submit a trail review.')
        return redirect('home')
    return render(request, 'trail_review_rating.html')

@login_required(login_url='login')
def comment(request):
    return render(request, 'comment_form.html')


# when an authenticated user tries to access a page they are not authorised to view this blocks them accessing it and sends them to the home page with an error msg.
# if its a unauthenticated user it sends them to the login page in the case its an admin that forgot to login
@login_required(login_url='login')
def trail_approval(request):
    if not request.user.has_perm('auth.view_user'):
        messages.error(request, "You are not authorized to view this page!")
        return redirect('home')
    return render(request, 'admin_trail_approval_form.html')

@login_required(login_url='login')
def user_management(request):
    if not request.user.has_perm('auth.view_user'):
        messages.error(request, "You are not authorized to view this page!")
        return redirect('home')
    return render(request, 'user_management_form.html')

@login_required(login_url='login')
def reported_review(request):
    if not request.user.has_perm('auth.view_user'):
        messages.error(request, "You are not authorized to view this page!")
        return redirect('home')
    return render(request, 'reported_content_review_form.html')


# these functions are used to register a new user
User = get_user_model()

def validateemail(email):
    try:
        validate_email(email)
        return ""
    except ValidationError as e:
        return str(e.message)

@transaction.atomic
def create_user(request):
    if request.user.is_authenticated:
        messages.error(request, "Already logged in!")
        return redirect('home')

    if request.method == "POST":
        field_errors = {}
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirmPassword')

        if not email:
            field_errors['email'] = 'Please enter email.'
        else:
            validation_error = validateemail(email)
            if validation_error:
                field_errors['email'] = 'Invalid email address.'
            elif User.objects.filter(username=email).exists() or User.objects.filter(email=email).exists():
                field_errors['email'] = 'Email already in use.'

        import re
        password_regex = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[!@#$%^()\-\]])[\S]{10,}$'
        if not password or not re.match(password_regex, password):
            field_errors['password'] = 'Password must be at least 10 characters long, with no spaces and include at least one uppercase letter, one lowercase letter, one number and one special character.'

        if password != confirm_password:
            field_errors['confirmPassword'] = 'Passwords do not match.'

        if field_errors:
            return render(request, 'user_registration_form.html', {'field_errors': field_errors})

        try:
            user = User.objects.create_user(username=email, email=email, password=password)
        except Exception as e:
            field_errors['email'] = str(e)
            return render(request, 'user_registration_form.html', {'field_errors': field_errors})

        try:
            custom_user = customUser(user=user)
            custom_user.save()
        except Exception as e:
            field_errors['email'] = f"Failed to create custom user: {str(e)}"
            return render(request, 'user_registration_form.html', {'field_errors': field_errors})

        return redirect('login')

    return render(request, 'user_registration_form.html')

# to log a user in, displays error msg for wrong password and if the email doesn't exist in the system
def login_view(request):
    if request.user.is_authenticated:
        messages.error(request, "Already logged in!")
        return redirect('home')

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = User.objects.filter(username=username).first()

        if user is not None:
            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                return redirect('home')
            else:
                return render(request, 'user_login_form.html', {'field_errors': {'password': 'Login Failure: Incorrect Password!'}})
        else:
            return render(request, 'user_login_form.html', {'field_errors': {'username': 'Account does not exist!'}})

    return render(request, 'user_login_form.html')


    


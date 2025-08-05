# SEF-Project starter repository Autumn 2025

## Brief Project Documentation
Add the required details as listed in the Project Specification

### Group Name: 

- Paramatta Group 14

### Group Member List:
List the **names** and **Student ID** for each team member.

1. **Student 1**: Dariush Karballai Hadi (22070851)
2. **Student 2**: Vrishtii Padhya (22035552)
3. **Student 3**: Aritra Das (22170085)
4. **Student 4**: Rowan McIntosh (20424190)
----  

### Installation and setup instructions.
Detail any relevant instructions that the marker will need to follow to set up your Django project for marking.

Please use python3 if you are on linux and mac. \
Please use python if you are on windows.

1.  Create a virtual enviroment: \
    For mac and linux: \
      python3 -m venv .venv \
      source .venv/bin/activate 
    
    For windows: \
    py -3 -m venv .venv \
    .venv\scripts\activate 

3.  Ensure Pip and Pillow are installed \
    Pip: \
    python -m pip install --upgrade pip 
    
    Pillow: \
    pip install Pillow 

5.  Install Django: \
    python -m pip install django 

6.  Make migrations \
    python manage.py makemigrations \
    python manage.py migrate

8.  Run the server: \
    python3 manage.py runserver 
----

### Brief user guide for using the application.
#### Landing Page

-  index.html

#### Main web pages and their purpose

- user_registration_form.html: This is where a user registers to the website. 
- user_login_form.html: This is where a user logs into the website. 
- trail_submission_form.html: This is where a user submits a new trail 
----

#### User credentials and their associated roles.
Ensure that the passwords are listed in **plain text**. All users that you have created in your database **must** be included.

- Email: jasonmason@gmail.com Password: Password123!
- Email: jane.doe07@hotmail.com Password: Password123!
-
----

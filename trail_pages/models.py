from django.db import models
from django.contrib.auth.models import User

class Trail(models.Model):
    DIFFICULTY_CHOICES = [
        ('Beginner', 'Beginner'),
        ('Intermediate', 'Intermediate'),
        ('Advanced', 'Advanced'),
    ]
    TRAIL_TYPE_CHOICES = [
        ('Loop', 'Loop'),
        ('Out & Back', 'Out & Back'),
        ('Point-to-Point', 'Point-to-Point'),
    ]
    TRAIL_CONDITION_CHOICES = [
        ('Muddy', 'Muddy'),
        ('Rocky', 'Rocky'),
        ('Icy', 'Icy'),
        ('Snowy', 'Snowy'),
        ('Dry', 'Dry'),
        ('Wet', 'Wet'),
        ('Hilly', 'Hilly'),
        ('Steep', 'Steep'),
    ]
    ACCESSIBILITY_CHOICES = [
        ('Wheelchair Accessible', 'Wheelchair Accessible'),
        ('Child-friendly', 'Child-friendly'),
        ('Dog-friendly', 'Dog-friendly'),
        ('Permit Required', 'Permit Required'),
    ]

    name = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    gps_coordinates = models.CharField(max_length=255, blank=True, null=True)
    start_point = models.CharField(max_length=255, blank=True, null=True)
    end_point = models.CharField(max_length=255, blank=True, null=True)
    distance = models.DecimalField(max_digits=255, decimal_places=2)
    elevation_gain = models.DecimalField(max_digits=255, decimal_places=2)
    difficulty_level = models.CharField(max_length=255, choices=DIFFICULTY_CHOICES)
    trail_type = models.CharField(max_length=255, choices=TRAIL_TYPE_CHOICES)
    estimated_time = models.DecimalField(max_digits=255, decimal_places=2)
    trail_conditions = models.CharField(max_length=255, blank=True)  # Store CSV of conditions
    accessibility = models.CharField(max_length=255, blank=True)     # Store CSV of accessibility options
    photo = models.ImageField(upload_to='trail_photos/', blank=True, null=True)
    user_notes = models.TextField(blank=True, null=True)

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    approval_status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending')
    
    admin_comments = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.approval_status})"

class TrailReview(models.Model):
    #the trail that is reviewed
    trail = models.ForeignKey(Trail, on_delete=models.CASCADE)
    #the person reviewing the trail
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE)
    #the person's rating
    rating = models.IntegerField()
    #the person's comments
    comment = models.TextField(blank=True)
    #Date the reviewer reviewed.
    date_posted = models.DateTimeField(auto_now_add=True)

#shows the details of the reviewer's name trail name and rating
    def __str__(self):
        return f"{self.reviewer.username} - {self.trail.name} ({self.rating}/5)"

from django.contrib import admin
from .models import Trail

# Register your models here.

@admin.register(Trail)
class adminTrailApproval(admin.ModelAdmin):
    # columns to display on the admin form
    list_display = ('name', 'location', 'approval_status', 'gps_coordinates', 'start_point', 'end_point', 'distance', 'elevation_gain', 'difficulty_level', 'trail_type', 'estimated_time', 'trail_conditions', 'accessibility', 'photo', 'user_notes')
    
    # filters that admins can use to filter trails
    list_filter = ('approval_status', 'difficulty_level', 'trail_type', 'trail_conditions', 'accessibility')
    
    # admins search trails using its name
    search_fields = ('name',)
    
    # actions admin can bulk do on trails
    actions = ['approve', 'reject', 'pending']
    
    # don't allow admins to edit user notes
    readonly_fields = ('user_notes',)
    
    def approve(self, request, queryset):
        queryset.update(approval_status='Approved')

    def reject(self, request, queryset):
        queryset.update(approval_status='Rejected')
        
    def pending(self, request, queryset):
        queryset.update(approval_status='Pending')
        
    # don't allow admins to add new trails
    def has_add_permission(self, request):
        if request.user.is_staff:
          return False
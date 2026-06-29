from django.contrib import admin
from .models import User, Donor, Receiver

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'role', 'phone_number', 'aadhar_number')
    list_filter = ('role',)
    search_fields = ('username', 'email', 'phone_number', 'aadhar_number')

@admin.register(Donor)
class DonorAdmin(admin.ModelAdmin):
    list_display = ('user', 'blood_group', 'address', 'latitude', 'longitude', 'travel_radius', 'availability')
    list_filter = ('blood_group', 'availability')
    search_fields = ('user__username', 'user__email', 'address')

@admin.register(Receiver)
class ReceiverAdmin(admin.ModelAdmin):
    list_display = ('user', 'blood_group', 'address', 'latitude', 'longitude')
    list_filter = ('blood_group',)
    search_fields = ('user__username', 'user__email', 'address')
    

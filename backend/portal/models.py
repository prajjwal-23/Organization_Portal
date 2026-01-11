from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Custom User model extending Django's AbstractUser.
    Supports two user types: Organization and Member.
    """
    USER_TYPE_CHOICES = (
        ('organization', 'Organization'),
        ('member', 'Member'),
    )
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES)
    
    def __str__(self):
        return f"{self.username} ({self.get_user_type_display()})"
    
    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'


class Organization(models.Model):
    """
    Organization profile model.
    One-to-One relationship with User model.
    Has many Members (one-to-many relationship).
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='organization')
    organization_name = models.CharField(max_length=255)
    contact_person = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.organization_name
    
    class Meta:
        verbose_name = 'Organization'
        verbose_name_plural = 'Organizations'
        ordering = ['-created_at']


class Member(models.Model):
    """
    Member profile model.
    One-to-One relationship with User model.
    Many-to-One relationship with Organization (belongs to one Organization).
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='member')
    organization = models.ForeignKey(
        Organization, 
        on_delete=models.CASCADE, 
        related_name='members',
        help_text='Organization this member belongs to'
    )
    full_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20)
    address = models.TextField()
    profile_picture = models.ImageField(
        upload_to='members/profiles/', 
        null=True, 
        blank=True,
        help_text='Member profile picture'
    )
    document = models.FileField(
        upload_to='members/documents/', 
        null=True, 
        blank=True,
        help_text='Member uploaded document'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.full_name} ({self.organization.organization_name})"
    
    class Meta:
        verbose_name = 'Member'
        verbose_name_plural = 'Members'
        ordering = ['-created_at']

from django.contrib import admin
from .models import User, Organization, Member

# Register models in admin panel
admin.site.register(User)
admin.site.register(Organization)
admin.site.register(Member)

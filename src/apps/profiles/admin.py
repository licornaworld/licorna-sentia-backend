from django.contrib import admin

from apps.profiles.models import ChildProfile, ParentProfile

admin.site.register(ParentProfile)
admin.site.register(ChildProfile)

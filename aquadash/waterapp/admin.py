from django.contrib import admin
from .models import Donation
from .models import WaterSource
from .models import ContactMessage

admin.site.register(Donation)
admin.site.register(WaterSource)
admin.site.register(ContactMessage)

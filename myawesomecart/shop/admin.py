from django.contrib import admin

# Register your models here.

from .models import Products
admin.site.register(Products)

from .models import Contacts
admin.site.register(Contacts)

from .models import Orders
admin.site.register(Orders)

from .models import Orderupdates
admin.site.register(Orderupdates)
from django.contrib import admin
from django.urls import path

from .import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index, name='ShopHome'),
    path('about/',views.about, name='AboutUs'),
    path('contact/',views.contact, name='ContactUs'),
    path('tracker/',views.tracker, name='TrackingStatus'),
    path('search/',views.search, name='Search'),
    path('productview/<int:myid>',views.productView, name='Productview'),
    path('checkout/',views.checkout, name='Checkout'),
    path('handlerequest/',views.handlerequest, name='HandleRequest'), # for payment
]
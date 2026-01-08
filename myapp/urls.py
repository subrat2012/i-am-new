from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from . import views

urlpatterns = [
    path('register/', views.register_user, name='register'),
    path('login/', views.login_user, name='login'),
    path('create-order/', views.create_order, name='create-order'),
    path('my-orders/', views.get_my_orders, name='my-orders'),
]
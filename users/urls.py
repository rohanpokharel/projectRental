from django.urls import path
from . import views

urlpatterns = [
    path('', views.landingPage, name = 'landingPage'),
    path('egrent/', views.main, name = 'main'),
    path('egrent/login/', views.loginUser, name = 'login'),
    path('egrent/register/', views.register, name = 'register'),
    path('egrent/userdashboard/', views.userdashboard, name='userdashboard'),
    path('egrent/logout', views.userLogout, name='logout')
]

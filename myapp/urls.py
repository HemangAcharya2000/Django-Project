from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.index,name='home'),
    path('register',views.register,name='register'),
    path('contact',views.contact,name='contact'),
    path('info',views.info,name='info'),
    path('login',views.loginUser,name='login'),
    path('logout',views.logoutUser,name='logout'),
    path('store',views.store,name='store'),
]
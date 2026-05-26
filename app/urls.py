from django.urls import path, include
from .import views

urlpatterns = [
  path('',views.registerpage,name='registerpage'),  
  path('register/',views.Userregister,name='register'),
  path('loginpage/',views.LoginPage,name='loginpage'),
  path('loginuser/',views.LoginUser,name='login'),
  

]

from django.urls import path, include
from . import views

urlpatterns = [
    path('',views.home, name='home'),
    path('aboutzz',views.aboutx, name='about2'),
    path('contact/<int:pk>',views.contact, name='contact'),
    path('delete/<int:pk>',views.delete_contact, name='delete'),
    path('add_contact/',views.add, name='add_contact'),
    path('login/',views.login_user, name='login'),
    path('logout/',views.logout_user, name='logout'),
    path('register/',views.register_user, name='register'),
    path('update_user/',views.update_user,name='update_user'),
    path('update_password',views.update_password,name='update_password'),
]


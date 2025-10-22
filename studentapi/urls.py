from django.urls import path
from . import views

urlpatterns=[
    path('create/', views.register_user, name='register_user'),
    path('list/', views.list_students, name='list_students'),
]
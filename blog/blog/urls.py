from django.urls import path
from login import views

urlpatterns = [
   path('add_user/', views.add_user),
   path('users/', views.users),
   path('', views.index),
   path('login/', views.login),
   path('logout/', views.logout_view),
   path('page1/', views.for_authorized),
   path('page2/', views.for_director),
]

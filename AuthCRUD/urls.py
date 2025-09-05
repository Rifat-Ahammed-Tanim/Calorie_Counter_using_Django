from django.urls import path
from .views import *

urlpatterns = [
    path('', login_view, name="login_page"),
    path('register/', register_view, name="register_page"),
    path('logout/', logout_view, name="logout"),
    
    path('profile/', profile_view, name="profile_view"),
    path('profile_update/', profile_update, name="profile_update"),
    
    path('dashboard/', dashboard, name="dashboard"),
    path('add_calorie/', add_calorie, name="add_calorie"),
    path('update_calorie/<str:pk>/', update_calorie, name="update_calorie"),
    path('delete_calorie/<str:pk>/', delete_calorie, name="delete_calorie"),
]
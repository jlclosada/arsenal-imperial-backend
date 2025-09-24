from django.urls import path
from .views import RegisterView, ProfileView, CustomAuthTokenByEmail

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomAuthTokenByEmail.as_view(), name='login'),
    path('profile/', ProfileView.as_view(), name='profile'),
]

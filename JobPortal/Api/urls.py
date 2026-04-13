from django.urls import path

from rest_framework_simplejwt.views import TokenVerifyView,TokenRefreshView
from .views import LoginView



urlpatterns=[
    path('login',LoginView.as_view(),name="Login"),
    path('token/refresh',TokenRefreshView.as_view(),name="Token_Refresh"),
    path('token/verify',TokenVerifyView.as_view(),name="Token_Verify"),
    
]


# HTTPie command to test login:
# http POST http://localhost:8000/api/login email=rahul@test.com password=Password@123
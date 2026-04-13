
from django.contrib import admin
from django.urls import path,include


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/',include('Api.urls')),
    path('candidate/',include('Candidate.urls')),
    path('recruiter/',include('Recruiter.urls')),
    path('',include("rest_framework.urls")),
]

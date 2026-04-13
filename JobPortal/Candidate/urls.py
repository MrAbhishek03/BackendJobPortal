from django.urls import path
from .views import CandidateProfileViewSet,CandidateJobApplicationViewSet,CandidateProfileAPIView

urlpatterns=[
    path('profile/',CandidateProfileViewSet.as_view({'get':'list','post':'create'}),name='candidate-profile'),
    path('applications/',CandidateJobApplicationViewSet.as_view({'get':'list','post':'create'}),name='candidate-job-applications'),
    path('profile/details/',CandidateProfileAPIView.as_view(),name='candidate-profile-details'),
]




# http POST http://localhost:8000/candidate/profile/ Authorization:"Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzc1Nzc1NTgyLCJpYXQiOjE3NzU2ODkxODIsImp0aSI6IjkzNWNhMWMzM2JkMjQzMWViNjQ1OTk0MDI2OWRiYjk5IiwidXNlcl9pZCI6IjUifQ.wvCPelqGL2R5ypbBX4lHPMkw3OkhgygxQ43Mui15h5E" phone="+1234567890" skills="Python, Django, REST API" education="Bachelor of Computer Science" experience="2 years as a backend developer"
# http POST http://localhost:8000/candidate/applications/ Authorization:"Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzczNjc3MjI0LCJpYXQiOjE3NzM1OTA4MjQsImp0aSI6IjQ5NTkwYjEzNDI0ZDQ1OTNiZTk0ZTFlYzA5MGE4MjY0IiwidXNlcl9pZCI6IjYifQ.UU7IM6Q-MTd4m2Y0Sh3E1R8016peodDFWjYcZG5nudA" job=8
# http GET http://localhost:8000/candidate/profile/details


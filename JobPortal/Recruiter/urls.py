from django.urls import path
from .views import RecruiterProfileViewSet,JobViewSet,JobApplicationViewSet,RecruiterProfileApiView

# HTTPie commands for testing authenticated profile endpoints:
# 1. Login to get access token:
# http POST http://localhost:8000/api/login/ email=recruiter@example.com password=yourpassword
#
# 2. Use the access token to access profile (replace YOUR_TOKEN with actual token):
# http GET http://localhost:8000/api/recruiter/profile/ Authorization:"Bearer YOUR_TOKEN"
#
# 3. Create/update profile:
# http POST http://localhost:8000/recruiter/profile/ Authorization:"Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzczNTA3NTc1LCJpYXQiOjE3NzM0MjExNzUsImp0aSI6Ijk3MjZjYzQ0NzM2YTQ0YmQ4OTcxM2YyMDMxMDU4NWVkIiwidXNlcl9pZCI6IjIifQ.7BAlMWVRdpy3Job941UtZpkVXGSOvcuBUBqgaKnAa10" company_name="My Company" company_website="https://example.com"

# 4. Get list of jobs posted by the recruiter:
# http GET http://localhost:8000/api/recruiter/jobs/ Authorization:"Bearer YOUR_TOKEN"
#
# 5. Create a new job:
# http POST http://localhost:8000/recruiter/jobs/ Authorization:"Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzczNTA3NTc1LCJpYXQiOjE3NzM0MjExNzUsImp0aSI6Ijk3MjZjYzQ0NzM2YTQ0YmQ4OTcxM2YyMDMxMDU4NWVkIiwidXNlcl9pZCI6IjIifQ.7BAlMWVRdpy3Job941UtZpkVXGSOvcuBUBqgaKnAa10" title="Software Engineer" description="Develop software" skills_required="Python, Django" salary=50000 location="Remote" job_type="full_time" experience_required="2 years"

urlpatterns=[
    path('profile/',RecruiterProfileViewSet.as_view({'get':'list','post':'create'}),name="Recruiter_Profile"),
    path('jobs/',JobViewSet.as_view({'get':'list','post':'create'}),name="Recruiter_Jobs"),
    path(
        'applications/<int:pk>/',
        JobApplicationViewSet.as_view({'patch': 'partial_update'}),
        name="update_application_status"
    ),
    path('profile/details/',RecruiterProfileApiView.as_view(),name="Recruiter_Profile_Details")
]

# http PATCH http://localhost:8000/recruiter/applications/11/ Authorization:"Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzczNzY0NDgzLCJpYXQiOjE3NzM2NzgwODMsImp0aSI6ImEwOWNiMjJkZTllYTQ0YzBiOTM0M2NjZGYxYWVmNjIxIiwidXNlcl9pZCI6IjMifQ._knZD8m-a4pcDKqObYTXVTgaTYWhhc7l9oujWOrvCm4" status="shortlisted" 
# http GET http://localhost:8000/api/recruiter/profile/details/ Authorization: "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzc2MDE0MzE0LCJpYXQiOjE3NzU5Mjc5MTQsImp0aSI6Ijc2ZTU3N2YyODhmYjQ3MTE5Y2IxZmE5NGZlMzlhMzM1IiwidXNlcl9pZCI6IjIifQ.5FhvQWHn8qss5awovoJvgCDM6ytWprF_heQRfvjIF7o"



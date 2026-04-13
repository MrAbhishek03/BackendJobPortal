from django.forms import ValidationError
from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from .Serializers import RecruiterSerializer,JobSerializer,JobApplicationSerializer,RecruiterProfileDetailSerializer
from Api.models import RecruiterProfile,Job,JobApplication,Notification
from rest_framework import status
from rest_framework import viewsets
from rest_framework.response import Response
from .celeryTask import send_email_task
# Create your views here.


class RecruiterProfileViewSet(viewsets.ModelViewSet):
    serializer_class = RecruiterSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return RecruiterProfile.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        if RecruiterProfile.objects.filter(user=self.request.user).exists():
            raise ValidationError("Recruiter profile already exists.")
        serializer.save(user=self.request.user)


class JobViewSet(viewsets.ModelViewSet):
    serializer_class=JobSerializer
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        return Job.objects.filter(recruiter=self.request.user)

    def perform_create(self, serializer):
        serializer.save(recruiter=self.request.user)



class JobApplicationViewSet(viewsets.ModelViewSet):
    serializer_class=JobApplicationSerializer
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        return JobApplication.objects.filter(job__recruiter=self.request.user)
    
    def perform_update(self, serializer):
        application = self.get_object()

        if application.job.recruiter != self.request.user:
            raise PermissionDenied("You are not allowed to update this application")

        application = serializer.save()   # updated object

        print(application.status, "updated status")

        send_email_task.delay(
            subject=f"Application Status Update : {application.job.title}",
            username=application.candidate.name,
            job_title=application.job.title,
            status=application.status,
            recipient_list=[application.candidate.email]
        )

        Notification.objects.create(
            user=application.candidate,
            message=f"Your application for '{application.job.title}' is {application.status}"
        )
            
        
class RecruiterProfileApiView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            profile=RecruiterProfile.objects.select_related('user').prefetch_related("user__jobs",'user__jobs__applications').get(user=request.user)
            print(profile)
            serializer=RecruiterProfileDetailSerializer(profile)
            return Response(serializer.data)
        except RecruiterProfile.DoesNotExist:
            return Response({"detail": "Recruiter profile not found."}, status=status.HTTP_404_NOT_FOUND)
 
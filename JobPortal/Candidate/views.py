from django.forms import ValidationError
from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from Api.models import CandidateProfile, JobApplication
from .Serializers import CandidateProfileSerializer, CandidateJobApplication,CandidateProfileDetailSerializer
from rest_framework.permissions import IsAuthenticated
from django.core.mail import send_mail
from django.conf import settings
from .CeleryTask import send_email_task
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

# Create your views here.


class CandidateProfileViewSet(ModelViewSet): 
    serializer_class = CandidateProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        data=CandidateProfile.objects.prefetch_related('user').filter(user=self.request.user)
        print(data)
       
            
        return data
        # return CandidateProfile.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        if CandidateProfile.objects.filter(user=self.request.user).exists():
            raise ValidationError("Candidate profile already exists.")
        serializer.save(user=self.request.user)


class CandidateJobApplicationViewSet(ModelViewSet):

    serializer_class = CandidateJobApplication
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return JobApplication.objects.filter(candidate=self.request.user)

    def perform_create(self, serializer):
        application=serializer.save(candidate=self.request.user)
        send_email_task.delay(
            subject=f"Job Application Submitted :  {application.job.title}", 
            username=self.request.user.name,
            job_title=application.job.title,
            applied_at=application.applied_at.strftime("%Y-%m-%d %H:%M:%S"),
            recipient_list=[self.request.user.email]
            )




class CandidateProfileAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            profile=CandidateProfile.objects.select_related('user').prefetch_related('user__job_applications','user__candidate_skills','user__notifications').get(user=request.user)
            # profile = CandidateProfile.objects.get(user=request.user)
            print(profile)
            serializer = CandidateProfileDetailSerializer(profile)
            return Response(serializer.data)
        except CandidateProfile.DoesNotExist:
            return Response({"detail": "Candidate profile not found."}, status=status.HTTP_404_NOT_FOUND)

         
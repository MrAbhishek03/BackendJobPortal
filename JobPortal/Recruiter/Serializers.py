from rest_framework import serializers
from Api.models import RecruiterProfile,Job,JobApplication


class RecruiterSerializer(serializers.ModelSerializer):
    class Meta:
        model=RecruiterProfile
        fields=['id','user_id','company_name','company_description','company_website']

class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model=Job
        fields = "__all__"
        read_only_fields = ["recruiter"]

class JobSerializer(serializers.ModelSerializer):
    applications = serializers.SerializerMethodField()

    class Meta:
        model = Job
        fields = "__all__"

    def get_applications(self, obj):
        return JobApplicationSerializer(obj.applications.all(), many=True).data

class JobApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model=JobApplication
        fields=['status'] 





class JobApplicationSerializer(serializers.ModelSerializer):
    candidate_name = serializers.CharField(source='candidate.name', read_only=True)
    candidate_email = serializers.EmailField(source='candidate.email', read_only=True)

    class Meta:
        model = JobApplication
        fields = [
            'id',
            'candidate',
            'candidate_name',
            'candidate_email',
            'resume',
            'status',
            'applied_at'
        ]

class JobSerializer(serializers.ModelSerializer):
    applications = JobApplicationSerializer(many=True, read_only=True)

    class Meta:
        model = Job
        fields = "__all__"

class RecruiterProfileDetailSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(source='user.email', read_only=True)
    name = serializers.CharField(source='user.name', read_only=True)
    role = serializers.CharField(source='user.role', read_only=True)

    jobs = JobSerializer(many=True, source='user.jobs', read_only=True)

    class Meta:
        model = RecruiterProfile
        fields = "__all__"







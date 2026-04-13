from rest_framework import serializers
from Api.models import CandidateProfile,JobApplication,User



class CandidateProfileSerializer(serializers.ModelSerializer):
    email=serializers.EmailField(source='user.email', read_only=True)
    name=serializers.CharField(source='user.name', read_only=True)
    role=serializers.CharField(source='user.role', read_only=True)

    class Meta:
        model=CandidateProfile
        fields="__all__"        
        read_only_fields = ["user"]
    
    def validate(self,data):
        user=self.context['request'].user
        if CandidateProfile.objects.filter(user=user, role='candidate').exists():
            raise serializers.ValidationError("Candidate profile already exists.")
 
class CandidateJobApplication(serializers.ModelSerializer):
    class Meta:
        model=JobApplication
        fields='__all__'
        read_only_fields = ["candidate"]

    def validate(self,data):
        user=self.context['request'].user
        data['status']='applied'
        if user.role !='candidate':
            raise serializers.ValidationError("Only candidates can apply for jobs.")
        
        # if not User.objects.filter(user=user.id, role='candidate').exists():
        #     raise serializers.ValidationError("Candidate profile does not exist Or role is different.")
        
        if data['status'] != 'applied':
            raise serializers.ValidationError("Invalid status. Status must be 'applied' when creating a job application.")
        return data



class CandidateProfileDetailSerializer(serializers.ModelSerializer):
    
    email=serializers.EmailField(source='user.email', read_only=True)
    name=serializers.CharField(source='user.name', read_only=True)
    role=serializers.CharField(source='user.role', read_only=True)
    job_applications=CandidateJobApplication(many=True, source='user.job_applications', read_only=True)
    candidate_skills=serializers.StringRelatedField(many=True, source='user.candidate_skills', read_only=True)
    notifications=serializers.StringRelatedField(many=True, source='user.notifications', read_only=True)

    class Meta:
        model=CandidateProfile
        fields="__all__"













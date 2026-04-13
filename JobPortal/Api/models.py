from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone
from rest_framework_simplejwt.tokens import RefreshToken
# Create your models here.


class UserManager(BaseUserManager):
    def create_user(self,email,password=None,**extra_fields):
        if not email:
            raise ValueError("Email is required")
        email=self.normalize_email(email)
        user=self.model(email=email,**extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    def create_superuser(self,email,password=None,**extra_fields):
        extra_fields.setdefault("is_staff",True)
        extra_fields.setdefault("is_superuser",True)
        return self.create_user(email,password,**extra_fields)

Role_CHOICES = (
    ('recruiter', 'Recruiter'),
    ('candidate', 'Candidate'),
    ('job_seeker', 'Job Seeker'),
)


class User(AbstractBaseUser,PermissionsMixin):
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=255)
    role = models.CharField(max_length=50,choices=Role_CHOICES,default='candidate')
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name']
    objects = UserManager()

    def __str__(self):
        return f"{self.name} ({self.email}) - {self.role}"
    

class UserToken(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name='tokens')
    access=models.TextField(null=True,blank=True)
    refresh=models.TextField(null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"Tokens for {self.user.email}"
    

@receiver(post_save,sender=User)
def create_user_token(sender,instance=None,created=False,**kwargs):
    if created:
        refresh=RefreshToken.for_user(instance)
        UserToken.objects.create(
            user=instance,
            access=str(refresh.access_token),
            refresh=str(refresh)
        ) 
        


class CandidateProfile(models.Model):
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='candidate_profile')
    phone=models.CharField(max_length=20,null=True,blank=True)
    resume=models.FileField(upload_to='resumes/',null=True,blank=True)
    skills=models.TextField(null=True,blank=True)
    education=models.TextField(null=True,blank=True)
    experience=models.TextField(null=True,blank=True)
    education=models.TextField(null=True,blank=True)
    def __str__(self):
        return f"Candidate Profile for {self.user.email}"
    

class RecruiterProfile(models.Model):
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='recruiter_profile')
    company_name=models.CharField(max_length=255,null=True,blank=True)
    company_website=models.URLField(null=True,blank=True)
    company_location=models.CharField(max_length=255,null=True,blank=True)
    company_description=models.TextField(null=True,blank=True)
    phone=models.CharField(max_length=20,null=True,blank=True)
    def __str__(self):
        return f"Recruiter Profile for {self.user.email}"
    


class Job(models.Model):
    JOB_TYPE_CHOICES = (
        ('full_time', 'Full-time'),
        ('part_time', 'Part-time'),
        ('remote', 'Remote'),
    )

    recruiter = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='jobs',
    )
    title = models.CharField(max_length=255)
    description = models.TextField()
    skills_required = models.TextField(null=True, blank=True)
    salary = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    location = models.CharField(max_length=255, null=True, blank=True)
    job_type = models.CharField(max_length=20, choices=JOB_TYPE_CHOICES, default='full_time')
    experience_required = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.id} {self.title} @ {self.location} ({self.get_job_type_display()})"




class JobApplication(models.Model):
    STATUS_CHOICES = (
        ('applied', 'Applied'),
        ('shortlisted', 'Shortlisted'),
        ('rejected', 'Rejected'),
    )

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE,
        related_name='applications',
    )
    candidate = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='job_applications',
    )
    resume = models.FileField(upload_to='resumes/', null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='applied')
    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Application by {self.candidate.email} for {self.job.title} ({self.get_status_display()})"



class Skill(models.Model):
    skill_name=models.CharField(max_length=255,unique=True)
    def __str__(self):
        return self.skill_name
    



class CandidateSkill(models.Model):
    candidate=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='candidate_skills')
    skill=models.ForeignKey(Skill,on_delete=models.CASCADE,related_name='skills')
    def __str__(self):
        return f"{self.candidate.email} - {self.skill.skill_name}"



class Notification(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='notifications')
    message=models.TextField()
    is_read=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'{self.user.name}- {self.message[:15]}'
    


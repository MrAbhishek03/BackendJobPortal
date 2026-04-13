from django.contrib import admin
from django import forms
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.forms import UserCreationForm
from .models import (
    User,
    UserToken,
    CandidateProfile,
    RecruiterProfile,
    Job,
    JobApplication,
    Skill,
    CandidateSkill,
    Notification
)

# Register your models here.

class CustomUserCreationForm(forms.ModelForm):
    password1 = forms.CharField(label='Password', widget=forms.PasswordInput)
    password2 = forms.CharField(label='Password confirmation', widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ('email', 'name', 'role')

    def clean_password2(self):
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Passwords don't match")
        return password2

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])
        if commit:
            user.save()
        return user

# @admin.register(User)
class UserAdmin(BaseUserAdmin):

    list_display = ("email", "name", "role", "is_staff", "is_active")
    list_filter = ("role", "is_staff", "is_active")

    fieldsets = (
        ("User Info", {"fields": ("email", "password")}),
        ("Personal Info", {"fields": ("name", "role")}),
        ("Permissions", {"fields": ("is_staff", "is_active", "is_superuser", "groups", "user_permissions")}),
    )

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("email", "name", "role", "password1", "password2", "is_staff", "is_active"),
            },
        ),
    )

    search_fields = ("email", "name")
    ordering = ("email",)


admin.site.register(User, UserAdmin)



@admin.register(UserToken)
class UserTokenAdmin(admin.ModelAdmin):
    list_display = ('user', 'access', 'refresh', 'created_at')
    search_fields = ('user__email',)
    list_filter = ('created_at',)


@admin.register(CandidateProfile)
class CandidateProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone')
    search_fields = ('user__email', 'user__name', 'phone')


@admin.register(RecruiterProfile)
class RecruiterProfileAdmin(admin.ModelAdmin):
    list_display = ('id','user', 'company_name', 'company_location')
    search_fields = ('user__email', 'user__name', 'company_name')


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('id','title', 'recruiter', 'location', 'job_type', 'is_active', 'created_at')
    search_fields = ('title', 'recruiter__email', 'location')
    list_filter = ('job_type', 'is_active', 'created_at')


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ('id','job', 'candidate', 'status', 'applied_at')
    search_fields = ('job__title', 'candidate__email')
    list_filter = ('status', 'applied_at',)


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('skill_name',)
    search_fields = ('skill_name',)


@admin.register(CandidateSkill)
class CandidateSkillAdmin(admin.ModelAdmin):
    list_display = ('candidate', 'skill')
    search_fields = ('candidate__email', 'skill__skill_name')
    list_filter = ('skill__skill_name',)


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display=['id','message','is_read','created_at']

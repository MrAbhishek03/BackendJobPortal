from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings


@shared_task
def send_email_task(subject,username,job_title,status,recipient_list):
    send_mail(
        subject=subject,
        message=f'''
        Dear {username},

        The status of your application for the position of '{job_title}' has been updated to '{status}'.

        Best Regards,
        Recruitment Team
        Job Portal
        ''',
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=recipient_list,
        fail_silently=False,
    )
from celery import shared_task
from django.conf import settings

@shared_task
def send_email_task(subject, username, job_title, applied_at, recipient_list):
    from django.core.mail import send_mail
    

    send_mail(
        subject=subject,
        message=f'''
        Dear {username},

        Thank you for applying for the position of '{job_title}'.

        Your application has been successfully submitted and is currently under review by our recruitment team.

        Application Details:
        Job Title: {job_title}
        Application Date: {applied_at}

        If your profile matches the requirements, our team will contact you for the next steps.

        We appreciate your interest and wish you the best in your job search.

        Best Regards,
        Recruitment Team
        Job Portal
        ''',
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=recipient_list,
        fail_silently=False,
    )
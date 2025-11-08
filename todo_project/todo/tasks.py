from celery import shared_task
from django.core.mail import send_mail, get_connection
import ssl

@shared_task
def send_created_task_email(task_title):
    # SSL sertifikat təsdiqləmə problemlərini həll etmək üçün təsdiqlənməmiş SSL konteksti yarat
    try:
        # Sertifikatı yoxlamayan xüsusi SSL konteksti yarat
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        
        # Xüsusi SSL konteksti ilə email bağlantısı qur
        connection = get_connection()
        connection.ssl_context = ssl_context
        
        # Emaili xüsusi bağlantı ilə göndər
        send_mail(
            subject='New Created The Task',
            message=f'New Added the Task: {task_title}',
            from_email='eldar6251@gmail.com',
            recipient_list=['liyev8024@gmail.com'],
            fail_silently=False,
            connection=connection,
        )
    except Exception as e:
        print(f"Email göndərmə uğursuz oldu: {str(e)}")
        raise e
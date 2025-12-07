# tasks/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from .models import Task

# Señal que se dispara cada vez que se guarda una tarea
@receiver(post_save, sender=Task)
def send_task_notification(sender, instance, created, **kwargs):
    if created:  # Solo si la tarea es nueva
        subject = f"Nueva tarea asignada: {instance.title}"  # Asunto del email
        message = f"""
Hola {instance.assigned_to.username},

Se te ha asignado la tarea '{instance.title}' en la lista '{instance.tasklist.name}'.
Fecha límite: {instance.due_date}

Saludos,
El equipo de Mi Gestor de Tareas
"""
        recipient_list = [instance.assigned_to.email]  # Lista de destinatarios
        send_mail(subject, message, 'noreply@tareas.com', recipient_list)

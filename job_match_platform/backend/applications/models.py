import json
from django.db import models
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver
import redis

class Application(models.Model):
    class Status(models.TextChoices):
        APPLIED = 'APPLIED', 'Applied'
        INTERVIEW = 'INTERVIEW', 'Interview Scheduled'
        OFFER = 'OFFER', 'Offer Received'
        REJECTED = 'REJECTED', 'Rejected'

    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='applications')
    job = models.ForeignKey('jobs.JobPosting', on_delete=models.CASCADE, related_name='applications')
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.APPLIED)
    applied_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('student', 'job')

    def __str__(self):
        return f"{self.student.username} -> {self.job.title} ({self.status})"

# Real-time Signal
@receiver(post_save, sender=Application)
def notify_status_change(sender, instance, created, **kwargs):
    if not created:
        # Publish to Redis
        try:
            r = redis.Redis(host=settings.REDIS_HOST, port=settings.REDIS_PORT, db=0)
            message = {
                'type': 'status_update',
                'student_id': instance.student.id,
                'job_title': instance.job.title,
                'status': instance.status,
                'message': f"Your application for {instance.job.title} is now: {instance.status}"
            }
            channel = f"user_{instance.student.id}"
            r.publish(channel, json.dumps(message))
            print(f"Published update to channel {channel}")
        except Exception as e:
            print(f"Redis publish failed: {e}")

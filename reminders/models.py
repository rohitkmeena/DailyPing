# Create your models here.
from django.db import models


class Reminder(models.Model):
  title = models.CharField(max_length=200)

  description = models.TextField(blank=True)

  reminder_date = models.DateField()

  reminder_time = models.TimeField()

  repeat_type = models.CharField(
    max_length=20,
    choices=[
      ("once", "Once"),
      ("daily", "Daily"),
      ("weekly", "Weekly"),
    ],
    default="once",
  )

  is_active = models.BooleanField(default=True)

  is_completed = models.BooleanField(default=False)
  last_sent_at = models.DateTimeField(
  null=True,
  blank=True,
)


  created_at = models.DateTimeField(auto_now_add=True)
  telegram_enabled = models.BooleanField(default=True)

  updated_at = models.DateTimeField(auto_now=True)

  def __str__(self):
    return self.title

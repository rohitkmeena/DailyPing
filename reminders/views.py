from django.utils import timezone
from django.urls import reverse
from datetime import timedelta
from django.conf import settings
import requests
from reminders.telegram import check_telegram_connection
from django.shortcuts import get_object_or_404, redirect, render
from reminders.telegram import (
  check_telegram_connection,
  send_telegram_message,
)

from .forms import ReminderForm
from .models import Reminder
def dashboard(request):

  task_filter = request.GET.get(
    "filter",
    "all"
  )

  today = timezone.localdate()
  current_time = timezone.localtime().time()

  reminders = Reminder.objects.filter(
    reminder_date=today
  ).order_by(
    "reminder_time"
  )


  if task_filter == "pending":

    reminders = reminders.filter(
      is_completed=False
    )


  elif task_filter == "completed":

    reminders = reminders.filter(
      is_completed=True
    )


  upcoming_reminders = Reminder.objects.filter(
    reminder_date=today,
    is_completed=False,
    reminder_time__gte=current_time
  ).order_by(
    "reminder_time"
  )


  next_reminder = upcoming_reminders.first()


  completed_count = Reminder.objects.filter(
    reminder_date=today,
    is_completed=True
  ).count()


  total_count = Reminder.objects.filter(
    reminder_date=today
  ).count()


  if total_count:

    completion_percentage = (
      completed_count / total_count
    ) * 100

  else:

    completion_percentage = 0


  return render(
    request,
    "reminders/dashboard.html",
    {
      "reminders": reminders,
      "next_reminder": next_reminder,
      "completed_count": completed_count,
      "total_count": total_count,
      "completion_percentage": completion_percentage,
      "task_filter": task_filter,
      "today": today,
      "current_time": current_time,
    },
  )
  
def add_reminder(request):

  if request.method == "POST":

    form = ReminderForm(request.POST)

    if form.is_valid():
      form.save()

      return redirect("dashboard")

  else:
    form = ReminderForm()

  return render(
    request,
    "reminders/add_reminder.html",
    {"form": form},
  )


def complete_reminder(request, reminder_id):

  task_filter = request.POST.get(
    "filter",
    "all"
  )

  if request.method == "POST":

    reminder = get_object_or_404(
      Reminder,
      id=reminder_id,
    )

    reminder.is_completed = True

    reminder.save(
      update_fields=["is_completed"]
    )

  return redirect(
    f"{reverse('dashboard')}?filter={task_filter}"
  )
def delete_reminder(request, reminder_id):

  if request.method == "POST":

    reminder = get_object_or_404(
      Reminder,
      id=reminder_id
    )

    reminder.delete()

  return redirect("dashboard")


def edit_reminder(request, reminder_id):

  reminder = get_object_or_404(
    Reminder,
    id=reminder_id
  )

  if request.method == "POST":

    form = ReminderForm(
      request.POST,
      instance=reminder
    )

    if form.is_valid():
      form.save()

      return redirect("dashboard")

  else:

    form = ReminderForm(
      instance=reminder
    )

  return render(
    request,
    "reminders/add_reminder.html",
    {
      "form": form,
      "edit_mode": True,
    },
  )

def settings_view(request):
  telegram_connected = check_telegram_connection()
  test_message_sent = False
  telegram_error = False

  if request.method == "POST":
    if telegram_connected:
      try:
        send_telegram_message(
          "🔔 DailyPing test message\n\n"
          "Telegram notifications are working!"
        )

        test_message_sent = True

      except requests.RequestException:
        telegram_error = True

  return render(
    request,
    "reminders/settings.html",
    {
      "telegram_connected": telegram_connected,
      "test_message_sent": test_message_sent,
      "telegram_error": telegram_error,
    },
  )
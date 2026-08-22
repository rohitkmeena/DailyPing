import requests

from django.conf import settings
from django.utils import timezone

from .models import Reminder


def send_telegram_message(message):
  url = (
    f"https://api.telegram.org/"
    f"bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage"
  )

  data = {
    "chat_id": settings.TELEGRAM_CHAT_ID,
    "text": message,
  }

  response = requests.post(
    url,
    data=data,
    timeout=10,
  )

  response.raise_for_status()

  return response.json()


def send_reminder_notification(reminder):
  message = (
    "🔔 DailyPing Reminder\n\n"
    f"📌 {reminder.title}\n"
  )

  if reminder.description:
    message += (
      f"📝 {reminder.description}\n"
    )

  message += (
    f"📅 {reminder.reminder_date.strftime('%d %b %Y')}\n"
    f"⏰ {reminder.reminder_time.strftime('%I:%M %p')}"
  )

  return send_telegram_message(message)

def should_send_reminder(reminder, current_date):
  if reminder.repeat_type == "once":
    return reminder.reminder_date == current_date

  if reminder.repeat_type == "daily":
    return reminder.reminder_date <= current_date

  if reminder.repeat_type == "weekly":
    days_difference = (
      current_date - reminder.reminder_date
    ).days

    return (
      days_difference >= 0
      and days_difference % 7 == 0
    )

  return False


def check_due_reminders():
  now = timezone.localtime()

  reminders = Reminder.objects.filter(
    reminder_date__lte=now.date(),
    is_active=True,
    is_completed=False,
    telegram_enabled=True,
  )

  sent_count = 0

  for reminder in reminders:
    if not should_send_reminder(
      reminder,
      now.date(),
    ):
      continue

    if reminder.reminder_time > now.time():
      continue

    if (
      reminder.last_sent_at
      and reminder.last_sent_at.date() == now.date()
    ):
      continue

    try:
      send_reminder_notification(reminder)

    except requests.RequestException as error:
      print(
        f"Telegram notification failed for "
        f"'{reminder.title}': {error}"
      )
      continue

    reminder.last_sent_at = now

    reminder.save(
      update_fields=[
        "last_sent_at",
      ]
    )

    print(
      f"Telegram sent: '{reminder.title}'"
    )

    sent_count += 1

  return sent_count

def check_telegram_connection():
  url = (
    f"https://api.telegram.org/"
    f"bot{settings.TELEGRAM_BOT_TOKEN}/getMe"
  )

  try:
    response = requests.get(
      url,
      timeout=10,
    )

    response.raise_for_status()

    data = response.json()

    return data.get("ok", False)

  except requests.RequestException:
    return False
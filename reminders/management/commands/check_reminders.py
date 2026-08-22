import time

from django.core.management.base import BaseCommand

from reminders.telegram import check_due_reminders


class Command(BaseCommand):
  help = "Check for due reminders and send Telegram notifications."

  def handle(self, *args, **options):
    self.stdout.write(
      self.style.SUCCESS(
        "DailyPing reminder checker started."
      )
    )

    while True:
      sent_count = check_due_reminders()

      if sent_count:
        self.stdout.write(
          self.style.SUCCESS(
            f"Sent {sent_count} reminder(s)."
          )
        )
      else:
        self.stdout.write(
          "No reminders due."
        )

      time.sleep(30)
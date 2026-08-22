from django import forms

from .models import Reminder


class ReminderForm(forms.ModelForm):
  class Meta:
    model = Reminder
    fields = [
      "title",
      "description",
      "reminder_date",
      "reminder_time",
      "repeat_type",
      "is_active",
      "telegram_enabled",
    ]

    widgets = {
      "telegram_enabled": forms.CheckboxInput(
        attrs={
          "class": "telegram-checkbox",
        }
      ),
      "title": forms.TextInput(
        attrs={"placeholder": "What do you want to remember?"}
      ),
      "description": forms.Textarea(
        attrs={"placeholder": "Add some details...", "rows": 4}
      ),
      "reminder_date": forms.DateInput(attrs={"type": "date"}),
      "reminder_time": forms.TimeInput(attrs={"type": "time"}),
      "repeat_type": forms.Select(),
      "is_active": forms.CheckboxInput(),
    }

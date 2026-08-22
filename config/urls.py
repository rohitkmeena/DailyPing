"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
  https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
  1. Add an import:  from my_app import views
  2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
  1. Add an import:  from other_app.views import Home
  2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
  1. Import the include() function: from django.urls import include, path
  2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from reminders.views import (
  add_reminder,
  complete_reminder,
  dashboard,
  delete_reminder,
  edit_reminder,
  settings_view,
)

urlpatterns = [
  path("admin/", admin.site.urls),
  path("", dashboard, name="dashboard"),
  path("add/", add_reminder, name="add_reminder"),
  path("complete/<int:reminder_id>/", complete_reminder, name="complete_reminder"),
  path("delete/<int:reminder_id>/", delete_reminder, name="delete_reminder"),
  path("edit/<int:reminder_id>/", edit_reminder, name="edit_reminder"),
  path(
  "settings/",settings_view,name="settings",),
]

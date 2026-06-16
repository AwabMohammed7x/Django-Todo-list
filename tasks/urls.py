"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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

from tasks import views 


urlpatterns = [
    path("", views.home, name="home"),
    path("add_task/", views.Add_task.as_view(), name="add_task"),
    path("task_list/", views.Task_list.as_view(), name="task_list"),
    path("update_task/<int:pk>/", views.Update_task.as_view(), name="update_task"),
    path("delete_task/<int:pk>/", views.Delete_task.as_view(), name="delete_task"),
    path("about/", views.About.as_view(), name="about"),
    path("report/",views.Formview.as_view(),name="report"),
    path("details/<int:pk>/", views.Details.as_view(), name="details"),
    path('task/<int:pk>/complete/', views.complete_task_action, name='complete_task_action'),
]

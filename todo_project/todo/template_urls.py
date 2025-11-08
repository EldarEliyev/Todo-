from django.urls import path
from . import template_views as views_template

urlpatterns = [
    path('tasks/',  views_template.task_list,  name="task_list"),
    path('create_task/',  views_template.create_task,  name="create_task"),
    path('update_task/<int:pk>/',  views_template.update_task,  name="update_task"),
    path('delete_task/<int:pk>/',  views_template.delete_task,  name="delete_task"),
]

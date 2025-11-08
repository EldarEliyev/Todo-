from django.urls import path
from . import swagger_api_views

urlpatterns = [
    path('tasks/', swagger_api_views.task_list, name='task-list'),
    path('tasks/create/', swagger_api_views.create_task, name='task-create'),
    path('tasks/<int:pk>/', swagger_api_views.task_detail, name='task-detail'),
    path('tasks/<int:pk>/update/', swagger_api_views.update_task, name='task-update'),
    path('tasks/<int:pk>/partial-update/', swagger_api_views.partial_update_task, name='task-partial-update'),
    path('tasks/<int:pk>/delete/', swagger_api_views.delete_task, name='task-delete'),
    path('tasks/<int:pk>/like/', swagger_api_views.toggle_task_like, name='task-like'),
    path('tasks/search/<str:keyword>/', swagger_api_views.search_task, name='task-search'),
]

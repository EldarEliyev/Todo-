from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from.models import Task, Like 
from.serializers import TaskSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi


@swagger_auto_schema(
    method='post',
    operation_description='Tapsiriga like elave edir ve ya silir.',
    responses={200: openapi.Response('Like status',  schema=openapi.Schema(type=openapi.TYPE_OBJECT,  properties={"message": openapi.Schema(type=openapi.TYPE_STRING), "like_count": openapi.Schema(type=openapi.TYPE_INTEGER)}))}
)

@api_view(['POST'])
def toggle_task_like(request, pk=None):
    task = get_object_or_404(Task,  pk=pk)
    like = Like.objects.filter(task=task).first()

    if like:
        like.delete()
        message = "Like Removed Task"
    else:
        Like.objects.create(task=task)
        message = "Like added successfully Task"

    return Response({"message": message,  "like_count": task.task_likes.count()})


@swagger_auto_schema(
    method='get',
    operation_description='Butun tasklari siyahi seklinde qaytarir.',
    responses={200: TaskSerializer(many=True)}
)

@api_view(['GET'])
def task_list(request):
    task = Task.objects.all()
    serializer = TaskSerializer(task, many=True)
    return Response(serializer.data)

@swagger_auto_schema(
    method='post',
    operation_description='Yeni tapsiriq yaradir.',
    request_body=TaskSerializer,
    responses={201: TaskSerializer}
)

@api_view(['POST'])
def create_task(request):
    serializer = TaskSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,  status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@swagger_auto_schema(
    method='get',
    operation_description='Tapsirigin detallarini gosterir.',
    responses={200: TaskSerializer,  404: "Not found"}
)

@api_view(['GET'])
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    serializer = TaskSerializer(task)
    return Response(serializer.data)

@swagger_auto_schema(
    method='put',
    operation_description='Tapsirigi tam yenileyir.',
    request_body=TaskSerializer,
    responses={200: TaskSerializer}
)

@api_view(['PUT'])
def update_task(request, pk):
    task_item = get_object_or_404(Task, pk=pk)
    serializer = TaskSerializer(task_item,  data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors,  status=status.HTTP_400_BAD_REQUEST)


@swagger_auto_schema(
    method='patch',
    operation_description='Tapsirigi qismen yenileyir.',
    request_body=TaskSerializer,
    responses={200: TaskSerializer}
)

@api_view(['PATCH'])
def partial_update_task(request,  pk):
    task = get_object_or_404(Task,  pk=pk)
    serializer = TaskSerializer(task,  data=request.data,  partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors,  status=status.HTTP_400_BAD_REQUEST)

@swagger_auto_schema(
    method='delete',
    operation_description='Tapsirigi silir.',
    responses={204: 'Deleted'}
)

@api_view(['DELETE'])
def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)

@swagger_auto_schema(
    method='get',
    manual_parameters=[
        openapi.Parameter(
            'keyword', openapi.IN_PATH, description="Axtaris sozu", type=openapi.TYPE_STRING
        ),
    ],
    operation_description="Basliga gore axtarir",
    responses={200: TaskSerializer(many=True)}
)

@api_view(['GET'])
def search_task(request,  keyword):
    task_item = Task.objects.filter(title__icontains=keyword)
    serializer = TaskSerializer(task_item, many=True)
    return Response(serializer.data)



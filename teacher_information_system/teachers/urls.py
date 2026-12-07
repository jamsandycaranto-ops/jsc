
from django.urls import path
from . import views as jsc_views

urlpatterns = [
    path('list/', jsc_views.teacher_list, name='teacher_list'),
    path('create/', jsc_views.teacher_create, name='teacher_create'),
    path('update/<int:pk>/', jsc_views.teacher_update, name='teacher_update'),
    path('delete/<int:pk>/', jsc_views.teacher_delete, name='teacher_delete'),
]


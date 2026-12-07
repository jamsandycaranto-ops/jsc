
from django.urls import path
from . import views as jsc_views

urlpatterns = [
    path('', jsc_views.portal_home, name='portal_home'),
    path('list/', jsc_views.student_list, name='student_list'),
    path('create/', jsc_views.student_create, name='student_create'),
    path('update/<int:pk>/', jsc_views.student_update, name='student_update'),
    path('delete/<int:pk>/', jsc_views.student_delete, name='student_delete'),
]


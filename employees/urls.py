from django.urls import path
from . import views

urlpatterns = [
    path('', views.tree_view, name='tree'),
    path('employees/', views.employee_list, name='employee_list'),
    path('employees/create/', views.employee_create, name='employee_create'),
    path('employees/<int:pk>/edit/', views.employee_edit, name='employee_edit'),
    path('employees/<int:pk>/delete/', views.employee_delete, name='employee_delete'),
    path('api/tree/<int:employee_id>/', views.api_tree_children, name='api_tree_children'),
    path('api/sort/', views.api_sort, name='api_sort'),
    path('api/reparent/', views.api_reparent, name='api_reparent'),
]
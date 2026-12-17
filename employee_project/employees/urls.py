from django.urls import path,include 
from rest_framework.routers import DefaultRouter
from .views import(
    EmployeeListView,
    EmployeeCreateView,
    EmployeeUpdateView,
    EmployeeDeleteView
)
from .api_views import EmployeeViewSet
router=DefaultRouter()
router.register('employees',EmployeeViewSet)
urlpatterns=[
    path('',EmployeeListView.as_view(),name='employee_list'),
    path('add/',EmployeeCreateView.as_view(),name='employee_add'),
    path('update/<int:pk>/',EmployeeUpdateView.as_view(),name='employee_update'),
    path('delete/<int:pk>/',EmployeeDeleteView.as_view(),name='employee_delete'),
    path('api/',include(router.urls)),
    
]
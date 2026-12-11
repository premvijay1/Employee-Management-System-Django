from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    path('', views.dashboard, name='dashboard'),
    path('add/', views.add_employee, name='add_employee'),
    path('employees/', views.employee_list, name='employee_list'),
    path('edit/<int:id>/', views.edit_employee, name='edit_employee'),
    path('delete/<int:id>/', views.delete_employee, name='delete_employee'),
    path('settings/', views.settings_page, name='settings'),
    path(
    'change-password/',
    auth_views.PasswordChangeView.as_view(
        template_name='employees/change_password.html',
        success_url='/settings/'
    ),
    name='password_change'
),
]
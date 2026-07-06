from django.urls import path, include
from rest_framework.routers import DefaultRouter

from api.v1.views import (
    LoginView,
    LogoutView,
    RefreshTokenView,
    ChangePasswordView,
    EmployeeViewSet,
    DepartmentViewSet,
    AuditLogViewSet,
    UserViewSet,
    PayrollViewSet,
    AttendanceViewSet,
    RawSQLReportsView,
    DashboardStatsView
)

router = DefaultRouter()
router.register('employees', EmployeeViewSet, basename='employee-v1')
router.register('departments', DepartmentViewSet, basename='department-v1')
router.register('audit-logs', AuditLogViewSet, basename='audit-log-v1')
router.register('users', UserViewSet, basename='user-v1')
router.register('payroll', PayrollViewSet, basename='payroll-v1')
router.register('attendance', AttendanceViewSet, basename='attendance-v1')

urlpatterns = [
    path('auth/login/', LoginView.as_view(), name='login-v1'),
    path('auth/logout/', LogoutView.as_view(), name='logout-v1'),
    path('auth/refresh/', RefreshTokenView.as_view(), name='refresh-v1'),
    path('auth/change-password/', ChangePasswordView.as_view(), name='change-password-v1'),
    path('dashboard/stats/', DashboardStatsView.as_view(), name='dashboard-stats-v1'),
    path('reports/<str:report_type>/', RawSQLReportsView.as_view(), name='reports-v1'),
    path('', include(router.urls)),
]

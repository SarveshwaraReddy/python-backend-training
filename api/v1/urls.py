from django.urls import path, include
from rest_framework.routers import DefaultRouter

from api.v1.views import (
    EmployeeViewSet,
    DepartmentViewSet,
    AuditLogViewSet,
    UserViewSet,
    PayrollViewSet,
    AttendanceViewSet,
    RawSQLReportsView,
    DashboardStatsView
)
from accounts.urls import api_urlpatterns as accounts_api_urls
from accounts.views import ProfileView, APILoginView

router = DefaultRouter()
router.register('employees', EmployeeViewSet, basename='employee-v1')
router.register('departments', DepartmentViewSet, basename='department-v1')
router.register('audit-logs', AuditLogViewSet, basename='audit-log-v1')
router.register('users', UserViewSet, basename='user-v1')
router.register('payroll', PayrollViewSet, basename='payroll-v1')
router.register('attendance', AttendanceViewSet, basename='attendance-v1')

urlpatterns = [
    path('auth/login/', APILoginView.as_view(), name='login-v1'),
    path('auth/', include(accounts_api_urls)),
    path('profile/', ProfileView.as_view(), name='profile-v1'),
    path('dashboard/stats/', DashboardStatsView.as_view(), name='dashboard-stats-v1'),
    path('reports/<str:report_type>/', RawSQLReportsView.as_view(), name='reports-v1'),
    path('', include(router.urls)),
]

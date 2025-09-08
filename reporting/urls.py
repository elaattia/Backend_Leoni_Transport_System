from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import FeedbackViewSet, OptimizationResultViewSet,ReportingSummaryView, ActionLogViewSet

router = DefaultRouter()
router.register(r'feedbacks', FeedbackViewSet, basename='feedback')
router.register(r'optimizations', OptimizationResultViewSet, basename='optimizations')
router.register(r'logs', ActionLogViewSet, basename='actionlog')

urlpatterns = [
    path('', include(router.urls)),
    path('summary/', ReportingSummaryView.as_view(), name='reporting-summary'),
]

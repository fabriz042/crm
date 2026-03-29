from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from app.users.views import UserViewSet
from app.companies.views import CompanyViewSet
from app.customers.views import CustomerViewSet
from app.interactions.views import InteractionViewSet

router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')
router.register(r'companies', CompanyViewSet, basename='company')
router.register(r'customers', CustomerViewSet, basename='customer')
router.register(r'interactions', InteractionViewSet, basename='interaction')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]

"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)
from library import views

router = DefaultRouter()
router.register(r'members', views.MemberViewSet)
router.register(r'books', views.BookViewSet)
router.register(r'borrowings', views.BorrowingViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Authentication Token
    path('api-token-auth/', obtain_auth_token),
    
    # Basic FBVs
    path('get_all_members/', views.get_all_members),
    path('get_all_books/', views.get_all_books),
    path('get_all_borrowings/', views.get_all_borrowings),
    path('get_unpaid_borrowings/', views.get_unpaid_borrowings),
    
    # DRF FBVs (GET, POST, PUT, DELETE & Search)
    path('get_member_by_name/<str:name>/', views.get_member_by_name),
    path('fbv_members/', views.fbv_members),
    path('fbv_member_detail/<int:pk>/', views.fbv_member_detail),
    
    # ViewSets
    path('api/', include(router.urls)),

    # Generate OpenAPI Schema
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),

    # Swagger UI
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),

    # ReDoc UI
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]
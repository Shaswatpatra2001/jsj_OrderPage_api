from django.contrib import admin
from django.urls import path, re_path
from orders import views
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="Order Management API",
        default_version='v1',
        description="API for managing orders, payments, and shipping addresses",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="contact@orders.local"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

# Import the schemas from swagger
from .swagger import (
    create_order_schema,
    order_list_schema, 
    order_detail_schema,
    update_order_status_schema,
    initiate_payment_schema,
    confirm_payment_schema,
    cancel_order_schema,
    create_shipping_address_schema
)

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Swagger URLs
    re_path(r'^swagger(?P<format>\.json|\.yaml)$', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    
    # Order APIs with Swagger documentation
    path('api/orders/', create_order_schema(views.create_order), name='create-order'),
    path('api/orders/list/', order_list_schema(views.order_list), name='order-list'),
    path('api/orders/<str:order_id>/', order_detail_schema(views.order_detail), name='order-detail'),
    path('api/orders/<str:order_id>/status/', update_order_status_schema(views.update_order_status), name='update-order-status'),
    path('api/orders/<str:order_id>/cancel/', cancel_order_schema(views.cancel_order), name='cancel-order'),
    
    # Payment APIs with Swagger documentation
    path('api/orders/<str:order_id>/initiate-payment/', initiate_payment_schema(views.initiate_payment), name='initiate-payment'),
    path('api/orders/<str:order_id>/confirm-payment/', confirm_payment_schema(views.confirm_payment), name='confirm-payment'),
    
    # Shipping Address API with Swagger documentation
    path('api/shipping-address/', create_shipping_address_schema(views.create_shipping_address), name='create-shipping-address'),
]
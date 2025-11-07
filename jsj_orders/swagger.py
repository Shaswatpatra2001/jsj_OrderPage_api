from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema

# Create order schema
create_order_schema = swagger_auto_schema(
    method='post',
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=['customer_id', 'shipping_address_id', 'cart_items'],
        properties={
            'customer_id': openapi.Schema(type=openapi.TYPE_INTEGER, description='Customer ID'),
            'shipping_address_id': openapi.Schema(type=openapi.TYPE_INTEGER, description='Shipping Address ID'),
            'cart_items': openapi.Schema(
                type=openapi.TYPE_ARRAY,
                items=openapi.Schema(
                    type=openapi.TYPE_OBJECT,
                    properties={
                        'product_id': openapi.Schema(type=openapi.TYPE_INTEGER),
                        'quantity': openapi.Schema(type=openapi.TYPE_INTEGER),
                        'unit_price': openapi.Schema(type=openapi.TYPE_NUMBER),
                    }
                )
            )
        }
    ),
    responses={
        201: openapi.Response('Order created successfully'),
        400: 'Bad Request'
    }
)

# Order list schema
order_list_schema = swagger_auto_schema(
    method='get',
    manual_parameters=[
        openapi.Parameter(
            'customer_id',
            openapi.IN_QUERY,
            description="Customer ID",
            type=openapi.TYPE_INTEGER,
            required=True
        )
    ],
    responses={200: 'List of orders'}
)

# Order detail schema
order_detail_schema = swagger_auto_schema(
    method='get',
    responses={200: 'Order details', 404: 'Order not found'}
)

# Update order status schema
update_order_status_schema = swagger_auto_schema(
    method='patch',
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=['status'],
        properties={
            'status': openapi.Schema(
                type=openapi.TYPE_STRING, 
                enum=['pending', 'confirmed', 'shipped', 'delivered', 'cancelled']
            )
        }
    ),
    responses={
        200: openapi.Response('Order status updated'),
        400: 'Bad Request',
        404: 'Order not found'
    }
)

# Initiate payment schema
initiate_payment_schema = swagger_auto_schema(
    method='post',
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=['payment_method'],
        properties={
            'payment_method': openapi.Schema(type=openapi.TYPE_STRING)
        }
    ),
    responses={
        200: openapi.Response('Payment initiated'),
        400: 'Bad Request',
        404: 'Order not found'
    }
)

# Confirm payment schema
confirm_payment_schema = swagger_auto_schema(
    method='post',
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=['payment_id', 'transaction_id'],
        properties={
            'payment_id': openapi.Schema(type=openapi.TYPE_STRING),
            'transaction_id': openapi.Schema(type=openapi.TYPE_STRING)
        }
    ),
    responses={
        200: openapi.Response('Payment confirmed'),
        400: 'Bad Request',
        404: 'Order not found'
    }
)

# Cancel order schema
cancel_order_schema = swagger_auto_schema(
    method='post',
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=['reason'],
        properties={
            'reason': openapi.Schema(type=openapi.TYPE_STRING)
        }
    ),
    responses={
        200: openapi.Response('Order cancelled'),
        400: 'Bad Request',
        404: 'Order not found'
    }
)

# Create shipping address schema
create_shipping_address_schema = swagger_auto_schema(
    method='post',
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        required=['customer_id', 'full_name', 'address_line1', 'city', 'state', 'postal_code', 'country', 'phone'],
        properties={
            'customer_id': openapi.Schema(type=openapi.TYPE_INTEGER),
            'full_name': openapi.Schema(type=openapi.TYPE_STRING),
            'address_line1': openapi.Schema(type=openapi.TYPE_STRING),
            'address_line2': openapi.Schema(type=openapi.TYPE_STRING),
            'city': openapi.Schema(type=openapi.TYPE_STRING),
            'state': openapi.Schema(type=openapi.TYPE_STRING),
            'postal_code': openapi.Schema(type=openapi.TYPE_STRING),
            'country': openapi.Schema(type=openapi.TYPE_STRING),
            'phone': openapi.Schema(type=openapi.TYPE_STRING),
        }
    ),
    responses={
        201: openapi.Response('Shipping address created'),
        400: 'Bad Request'
    }
)
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Order, OrderItem, ShippingAddress
from .serializers import (
    OrderSerializer, OrderCreateSerializer, OrderStatusUpdateSerializer,
    OrderCancellationSerializer, PaymentInitiationSerializer,
    PaymentConfirmationSerializer, ShippingAddressSerializer
)
import random
import string
from decimal import Decimal

def generate_order_id():
    return 'ORD' + ''.join(random.choices(string.digits, k=8))

@api_view(['POST'])
def create_order(request):
    serializer = OrderCreateSerializer(data=request.data)
    if serializer.is_valid():
        data = serializer.validated_data
        
        shipping_address = get_object_or_404(
            ShippingAddress, 
            id=data['shipping_address_id'],
            customer_id=data['customer_id']
        )
        
        cart_items = data['cart_items']
        valid_items = []
        subtotal = Decimal('0')
        
        for item in cart_items:
            product_id = item.get('product_id')
            quantity = int(item.get('quantity', 1))
            unit_price = Decimal(item.get('unit_price', '0'))
            
            in_stock = True
            
            if in_stock:
                item_total = unit_price * quantity
                subtotal += item_total
                valid_items.append({
                    'product_id': product_id,
                    'product_name': f"Product {product_id}",
                    'quantity': quantity,
                    'unit_price': unit_price,
                    'total_price': item_total
                })
        
        tax_rate = Decimal('0.1')
        shipping_cost = Decimal('10.00')
        tax_amount = subtotal * tax_rate
        total = subtotal + tax_amount + shipping_cost
        
        order = Order.objects.create(
            order_id=generate_order_id(),
            customer_id=data['customer_id'],
            shipping_address=shipping_address,
            subtotal=subtotal,
            tax_amount=tax_amount,
            shipping_cost=shipping_cost,
            total=total,
            status='pending',
            payment_status='pending'
        )
        
        for item_data in valid_items:
            OrderItem.objects.create(
                order=order,
                **item_data
            )
        
        order_serializer = OrderSerializer(order)
        return Response(order_serializer.data, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def order_list(request):
    customer_id = request.GET.get('customer_id')
    if not customer_id:
        return Response(
            {'error': 'customer_id parameter is required'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    orders = Order.objects.filter(customer_id=customer_id).order_by('-created_at')
    serializer = OrderSerializer(orders, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def order_detail(request, order_id):
    order = get_object_or_404(Order, order_id=order_id)
    serializer = OrderSerializer(order)
    return Response(serializer.data)

@api_view(['PATCH'])
def update_order_status(request, order_id):
    order = get_object_or_404(Order, order_id=order_id)
    serializer = OrderStatusUpdateSerializer(data=request.data)
    
    if serializer.is_valid():
        new_status = serializer.validated_data['status']
        order.status = new_status
        order.save()
        return Response({'status': 'Order status updated successfully'})
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def initiate_payment(request, order_id):
    order = get_object_or_404(Order, order_id=order_id)
    serializer = PaymentInitiationSerializer(data=request.data)
    
    if serializer.is_valid():
        payment_method = serializer.validated_data['payment_method']
        order.payment_status = 'processing'
        order.save()
        
        payment_data = {
            'order_id': order_id,
            'payment_status': 'initiated',
            'payment_method': payment_method,
            'amount': str(order.total),
            'payment_reference': 'PAY' + ''.join(random.choices(string.digits, k=8))
        }
        
        return Response(payment_data)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def confirm_payment(request, order_id):
    order = get_object_or_404(Order, order_id=order_id)
    serializer = PaymentConfirmationSerializer(data=request.data)
    
    if serializer.is_valid():
        order.payment_status = 'completed'
        order.status = 'confirmed'
        order.save()
        
        return Response({
            'status': 'Payment confirmed successfully',
            'order_status': order.status,
            'payment_status': order.payment_status
        })
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def cancel_order(request, order_id):
    order = get_object_or_404(Order, order_id=order_id)
    serializer = OrderCancellationSerializer(data=request.data)
    
    if serializer.is_valid():
        order.status = 'cancelled'
        order.cancellation_reason = serializer.validated_data['reason']
        order.payment_status = 'refunded' if order.payment_status == 'completed' else 'failed'
        order.save()
        
        for item in order.items.all():
            print(f"Restocking product {item.product_id}, quantity: {item.quantity}")
        
        return Response({'status': 'Order cancelled successfully'})
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def create_shipping_address(request):
    serializer = ShippingAddressSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
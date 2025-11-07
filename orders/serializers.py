from rest_framework import serializers
from .models import Order, OrderItem, ShippingAddress

class ShippingAddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShippingAddress
        fields = '__all__'

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['id', 'product_id', 'product_name', 'quantity', 'unit_price', 'total_price']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    shipping_address = ShippingAddressSerializer(read_only=True)

    class Meta:
        model = Order
        fields = '__all__'

class OrderCreateSerializer(serializers.Serializer):
    customer_id = serializers.IntegerField()
    shipping_address_id = serializers.IntegerField()
    cart_items = serializers.ListField()

class OrderStatusUpdateSerializer(serializers.Serializer):
    status = serializers.ChoiceField(choices=[
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'), 
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ])

class OrderCancellationSerializer(serializers.Serializer):
    reason = serializers.CharField()

class PaymentInitiationSerializer(serializers.Serializer):
    payment_method = serializers.CharField()

class PaymentConfirmationSerializer(serializers.Serializer):
    payment_id = serializers.CharField()
    transaction_id = serializers.CharField()
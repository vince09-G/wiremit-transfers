
from rest_framework import serializers
from decimal import Decimal

from customers.models import Customer, Recipient
from .models import Transfer
from .fee import calculate_fee


class TransferCreateSerializer(serializers.Serializer):

    customerId = serializers.PrimaryKeyRelatedField(
        queryset=Customer.objects.all()
    )

    recipientId = serializers.PrimaryKeyRelatedField(
        queryset=Recipient.objects.all()
    )

    amount = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        min_value=Decimal('10.00'),
        max_value=Decimal('1000.00')
    )
 
    def validate(self, data):

        customer = data['customerId']
        recipient = data['recipientId']

        if recipient.customer_id != customer.id:
            raise serializers.ValidationError({
                'recipientId': 'This recipient does not belong to this customer.'
            })

        return data

    def create(self, validated_data):

        amount = validated_data['amount']
        fee = calculate_fee(amount)

        transfer = Transfer.objects.create(
            customer=validated_data['customerId'],
            recipient=validated_data['recipientId'],
            amount=amount,
            fee=fee,
            total=amount + fee
        )

        return transfer


class TransferSerializer(serializers.ModelSerializer):

    class Meta:
        model = Transfer
        fields = [
            'id',
            'customer',
            'recipient',
            'amount',
            'fee',
            'total',
            'status',
            'created_at'
        ]

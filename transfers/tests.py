from django.test import TestCase

from rest_framework.test import APITestCase
from rest_framework import status

from customers.models import Customer, Recipient
from .models import Transfer

# Create your tests here.
from django.test import SimpleTestCase
from decimal import Decimal
from .fee import calculate_fee


class FeeCalculationTests(SimpleTestCase):

    def test_minimum_fee(self):
        self.assertEqual(calculate_fee('10.00'), Decimal('2.00'))

    def test_three_percent_fee(self):
        self.assertEqual(calculate_fee('100.00'), Decimal('3.00'))

    def test_maximum_amount(self):
        self.assertEqual(calculate_fee('1000.00'), Decimal('30.00'))

    def test_amount_below_minimum(self):
        with self.assertRaises(ValueError):
            calculate_fee('5.00')

    def test_amount_above_maximum(self):
        with self.assertRaises(ValueError):
            calculate_fee('1200.00')
    
    def test_fee_for_50(self):
        self.assertEqual(calculate_fee('50.00'), Decimal('2.00'))

    def test_fee_for_66_67(self):
        self.assertEqual(calculate_fee('66.67'), Decimal('2.00'))
    


class TransferAPITests(APITestCase):

    def setUp(self):

        self.customer = Customer.objects.create(
            full_name="John Moyo",
            email="john@test.com",
            phone="0771234567"
        )

        self.recipient = Recipient.objects.create(
            customer=self.customer,
            full_name="Peter Moyo",
            account_number="1234567890",
            bank_name="CBZ"
        )

    def test_create_transfer(self):

        response = self.client.post('/transfers/', {
            'customerId': self.customer.id,
            'recipientId': self.recipient.id,
            'amount': '100.00'
        }, format='json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['fee'], '3.00')
        self.assertEqual(response.data['total'], '103.00')
        self.assertEqual(response.data['status'], 'PENDING')

    def test_create_transfer_with_invalid_amount(self):

        response = self.client.post('/transfers/', {
            'customerId': self.customer.id,
            'recipientId': self.recipient.id,
            'amount': '5.00'
        }, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_cancel_transfer(self):

        transfer = Transfer.objects.create(
            customer=self.customer,
            recipient=self.recipient,
            amount='100.00',
            fee='3.00',
            total='103.00'
        )

        response = self.client.patch(
            f'/transfers/{transfer.id}/cancel/'
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], 'CANCELLED')

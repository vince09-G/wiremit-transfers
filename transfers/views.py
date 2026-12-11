from django.shortcuts import render

# Create your views here.

from django.db import connection
from django.shortcuts import get_object_or_404

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Transfer
from .serializers import TransferCreateSerializer, TransferSerializer


@api_view(['POST'])
def create_transfer(request):

    serializer = TransferCreateSerializer(data=request.data)

    if serializer.is_valid():
        transfer = serializer.save()

        response_serializer = TransferSerializer(transfer)

        return Response(
            response_serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(['GET'])
def get_transfer(request, transfer_id):

    transfer = get_object_or_404(Transfer, id=transfer_id)

    serializer = TransferSerializer(transfer)

    return Response(serializer.data)


@api_view(['PATCH'])
def cancel_transfer(request, transfer_id):

    transfer = get_object_or_404(Transfer, id=transfer_id)

    if transfer.status != 'PENDING':
        return Response(
            {'error': 'Only pending transfers can be cancelled.'},
            status=status.HTTP_409_CONFLICT
        )

    transfer.status = 'CANCELLED'
    transfer.save()

    serializer = TransferSerializer(transfer)

    return Response(serializer.data)


@api_view(['GET'])
def customer_transfers(request, customer_id):

    transfers = Transfer.objects.filter(
        customer_id=customer_id
    ).order_by('-created_at')

    transfer_status = request.query_params.get('status')

    if transfer_status:
        transfers = transfers.filter(status=transfer_status.upper())

    serializer = TransferSerializer(transfers, many=True)

    return Response(serializer.data)


@api_view(['GET'])
def health_check(request):

    try:
        with connection.cursor() as cursor:
            cursor.execute('SELECT 1')

        return Response({'status': 'ok'})

    except Exception:
        return Response(
            {'status': 'error', 'message': 'Database unavailable'},
            status=status.HTTP_503_SERVICE_UNAVAILABLE
        )

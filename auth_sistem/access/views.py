from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from users.permissions import IsAuthenticatedCustom
from .permissions import HasPermissions

class OrderListViews(APIView):
    permission_classes = [IsAuthenticatedCustom, HasPermissions]
    required_permission = 'view_orders'

    def get(self, request):
        return Response({
            'orders': [
                {'id': 1, 'name': 'item1'},
                {'id': 2, 'name': 'item2'},
            ]
        }, status=status.HTTP_200_OK)
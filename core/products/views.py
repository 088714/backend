from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Product
from rest_framework import serializers
from .models import Product
from django.http import HttpResponse
from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Product
from .selilezers import ProductSerializer
from rest_framework.decorators import permission_classes
from rest_framework.permissions import IsAuthenticated , IsAdminUser

# Create your views here.
"""

@api_view(['GET'])
def get_products(request):

    products = Product.objects.all()
    serializer = ProductSerializer(products,many=True, context={'request':request})
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_product(request):
    serializer = ProductSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=201)
    
    return Response(serializer.errors,status=400)

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_products(request,id):
    try:
        product = Product.objects.get(id=id)
    except Product.DoesNotExict:
        return Response(status=404)
    serializer = ProductSerializer(product,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=201)
    
@api_view(['DELETE'])
@permission_classes([IsAdminUser])
def delete_product(request, id):
    try:
        product = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response(status=404)

    product.delete()
    return Response({"message": "Product deleted successfully"}, status=200)



"""
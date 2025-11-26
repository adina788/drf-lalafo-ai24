from rest_framework import viewsets, permissions
from .models import Category, Product
from .serializers import CategorySerializers, ProductSerializers
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .filter import ProductFilter
from .pagination import ProductPagination

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializers

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['product_name']
    ordering_fields = ['create_date', 'price']
    filterset_class = ProductFilter
    pagination_class = ProductPagination
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
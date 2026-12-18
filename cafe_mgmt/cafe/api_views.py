from rest_framework import generics
from .models import CafeItem
from .serializers import CafeItemSerializer


class CafeItemListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = CafeItemSerializer

    def get_queryset(self):
        queryset = CafeItem.objects.all().order_by('-id')
        item_filter = self.request.query_params.get('filter')
        if item_filter in ('veg', 'non_veg'):
            queryset = queryset.filter(category=item_filter)
        return queryset


class CafeItemDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = CafeItem.objects.all()
    serializer_class = CafeItemSerializer
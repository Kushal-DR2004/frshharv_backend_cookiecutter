from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Farmer
from .serializers import FarmerSimpleSerializer
from .serializers import FarmerWithFarmSerializer


class FarmerViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = Farmer.objects.all()

    def get_serializer_class(self):
        if self.action == "list":
            return FarmerSimpleSerializer
        return FarmerWithFarmSerializer


# Create your views here.

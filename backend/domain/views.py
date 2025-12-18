from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import HairMaster
from .serializers import HairMasterSerializer


class HairMasterViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Read-only API for barbers / hair masters.
    Uses existing unmanaged HairMaster table in the domain app.
    """

    queryset = HairMaster.objects.select_related("salon").all()
    serializer_class = HairMasterSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]



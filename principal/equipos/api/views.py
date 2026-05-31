from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from equipos.models import Equipo
from equipos.api.serializers import EquipoSerializer
from rest_framework.permissions import AllowAny


class EquipoViewSet(ModelViewSet):
    permission_classes = [AllowAny]
    serializer_class   = EquipoSerializer
    queryset           = Equipo.objects.all()
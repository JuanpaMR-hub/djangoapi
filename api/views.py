from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from core.models import Persona
from .serializers import PersonaSerializer
from rest_framework.permissions import IsAuthenticated


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_persona(request):
    personas = PersonaSerializer(Persona.objects.all(),many =True)
    return Response(personas.data)

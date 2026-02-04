from django.shortcuts import render
from myapp.models import PersonDb
from myapp.serializers import PersonSerializer
from rest_framework.viewsets import ModelViewSet


# Create your views here.
class PersonAPI(ModelViewSet):
    serializer_class = PersonSerializer
    queryset = PersonDb.objects.all()
    model = PersonDb

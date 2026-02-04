from myapp.models import PersonDb
from rest_framework import serializers

class PersonSerializer(serializers.ModelSerializer):
    class Meta:
        model = PersonDb
        fields = '__all__'
        read_only_fields = ['id']
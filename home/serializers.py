from rest_framework import serializers
from .models import human




class HumanSerializer(serializers.ModelSerializer):
    name = serializers.CharField(max_length=100)
    age = serializers.IntegerField()
    gender_info=serializers.SerializerMethodField()
    class Meta:
        model = human
        fields = '__all__'

    def get_gender_info(self, obj):
        return {"gender":obj.name}
        

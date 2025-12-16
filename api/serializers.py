from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    """Serializer for Task model"""
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)
    
    class Meta:
        model = Task
        fields = (
            'id', 
            'title', 
            'description', 
            'status', 
            'created_by', 
            'created_by_username',
            'created_at', 
            'updated_at',
            'due_date'
        )
        read_only_fields = ('id', 'created_at', 'updated_at', 'created_by')

    def create(self, validated_data):
        # Automatically set the created_by field to the current user
        validated_data['created_by'] = self.context['request'].user
        return super().create(validated_data)

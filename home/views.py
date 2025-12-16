from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework import viewsets, status  # Added status import
from rest_framework.permissions import AllowAny
from .serializers import HumanSerializer
from .models import human  




class Human(viewsets.ModelViewSet):
    # Use the actual human model queryset
    queryset = human.objects.all()
    
    permission_classes = [AllowAny]
    serializer_class = HumanSerializer
    
    @action(detail=False, methods=['post'])
    def human_created(self, request, *args, **kwargs):
        print(request.data)
        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
    @action(detail=False, methods=['get'])
    def get_list(self, request):  # Fixed extra space
        queryset = human.objects.all()
        serializer = HumanSerializer(queryset, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def get_by_id(self, request, pk):
        print(pk)
        queryset = human.objects.get(id=pk)
        serializer = HumanSerializer(queryset, many=False)
        return Response(serializer.data)
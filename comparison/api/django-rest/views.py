from rest_framework import serializers, viewsets
# BEGIN finish
from rest_framework.decorators import action
from rest_framework.response import Response
# END finish
from .models import Todo


class TodoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Todo
        fields = "__all__"


class TodoViewSet(viewsets.ModelViewSet):
    queryset = Todo.objects.all()
    serializer_class = TodoSerializer
# BEGIN finish

    @action(detail=True, methods=["post"])
    def finish(self, request, pk=None):
        todo = self.get_object()
        todo.done = True
        todo.save()
        return Response(self.get_serializer(todo).data)
# END finish

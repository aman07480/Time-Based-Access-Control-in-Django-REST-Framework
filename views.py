from rest_framework.views import APIView
from rest_framework.response import Response
from .permissions import TimeBasedAccessPermission

class AttendanceAPI(APIView):
    permission_classes = [TimeBasedAccessPermission]

    def get(self, request):
        return Response({"message": "Welcome! Access is allowed in working hours."})

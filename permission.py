from rest_framework.permissions import BasePermission
from datetime import datetime, time
from rest_framework.exceptions import PermissionDenied

class TimeBasedAccessPermission(BasePermission):
    """
    Allows access only between defined hours.
    Example: 9 AM to 6 PM
    """

    allowed_start = time(9, 0)   # 09:00 AM
    allowed_end = time(18, 0)    # 06:00 PM

    def has_permission(self, request, view):
        now = datetime.now().time()

        if self.allowed_start <= now <= self.allowed_end:
            return True

        raise PermissionDenied(
            f"API accessible only between {self.allowed_start} and {self.allowed_end}"
        )

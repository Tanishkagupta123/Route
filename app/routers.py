from app.views import EmployeeViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'employees', EmployeeViewSet, basename='employee')
# router.register(r'users', UserViewSet, basename='user')
# router.register(r'students', StudentViewSet, basename='student')


urlpatterns = router.urls

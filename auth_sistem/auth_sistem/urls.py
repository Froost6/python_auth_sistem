from django.contrib import admin
from django.urls import path, include
from rest_framework.response import Response
from rest_framework.views import APIView



class TestApiView(APIView):
    def get(self, request):
        return Response({'status':'ok'})
    

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/test/', TestApiView.as_view()),
    path('api/users/', include('users.urls')),
    path('api/access/', include('access.urls'))
]

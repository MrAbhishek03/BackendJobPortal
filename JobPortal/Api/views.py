from django.shortcuts import render
from .models import User,UserToken
from .Serializers import LoginSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
# Create your views here.


class LoginView(APIView):
    def post(self,request):
        serializer=LoginSerializer(data=request.data)
        if serializer.is_valid():
            user=serializer.validated_data["user"]
            refresh = RefreshToken.for_user(user)
            UserToken.objects.create(
            user=user,
            access=str(refresh.access_token),
            refresh=str(refresh)
        )
            return Response({
                "access_token": str(refresh.access_token),
                "refresh_token": str(refresh),
                "email": user.email
            })
            




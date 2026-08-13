import random
from rest_framework.generics import GenericAPIView
from rest_framework.permissions import AllowAny , IsAuthenticated
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework import status
from .serializers import (LoginSerializers , RegisterSerializers , ProfileSerializers , ChangePasswordSerializer , DeactivateSerializer,
                          SendOTPSerializer , VerifyOTPSerializer , SendRegisterOTPSerializer , VerifyRegisterOTPSerializer , ResetOTPSerializer)
from rest_framework.views import APIView
from django.core.mail import send_mail
from .models import User , OTPCode
from django.utils import timezone
from datetime import timedelta



class LoginView(GenericAPIView):
    serializer_class = LoginSerializers
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.validated_data)
    

class RegisterView(GenericAPIView):
    serializer_class = RegisterSerializers
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.validated_data)
    

class ProfileView(GenericAPIView):
    serializer_class = ProfileSerializers
    permission_classes = [AllowAny]

    def get_object(self):
        return self.request.user

    def get(self, request):
        user = self.get_object()
        serializer = self.get_serializer(user)
        return Response(serializer.data)

    def put(self, request):
        user = self.get_object()
        serializer = self.get_serializer(user, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    

    def patch(self, request):
        user = self.get_object()
        serializer = self.get_serializer(user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    

class Change_PasswordView(GenericAPIView):
    serializer_class = ChangePasswordSerializer
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = self.get_serializer(data=request.data,context={"request": request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"detail": "Pssword changed successfully."})


class LogoutView(GenericAPIView):
    serializer_class = ChangePasswordSerializer
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        Token.objects.filter(user=user).delete()
        return Response({"detail": "Вы успешно вышли из системы."}, status=status.HTTP_200_OK)


class DeactivateView(GenericAPIView):
    serializer_class = DeactivateSerializer
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        if not serializer.validated_data.get('confirm'):
            raise serializers.ValidationError()
        user = request.user
        user.is_active = False
        user.save()
        return Response({"detail": "Вы аккаунт был деактивирован."}, status=status.HTTP_200_OK)


class SendOTPCodeView(APIView):
    def post(self, request):
        serializer = SendOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception = True)

        email = serializer.validated_data['email']
        
        OTPCode.objects.filter(email=email).delete()

        code = str(random.randint(100000,999999))

        OTPCode.objects.create(
            email=email,
            code=code,
            expire_at=timezone.now + timedelta(minutes=5)
        )

        send_mail(
            subject='Ваш код отправлен',
            message=f'вот ваш {code}',
            from_email='m92315496@gmail.com',
            recipient_list=[email]
        )
        return Response({"message": "Ваш код полетел"})
    

class VerifyOTPView(APIView):
    def post(self, request):
        serializer = VerifyOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        code = serializer.validated_data['code']

        otp = OTPCode.objects.filter(email=email, code=code).first()

        if otp is None:
            return Response({"error":"Сначала запросите пароль"}, status=status.HTTP_401_UNAUTHORIZED)
        
        if otp.is_expired:
            otp.delete()
            return Response({"error":"Код истек"}, status=status.HTTP_400_BAD_REQUEST)
        
        return Response({"message":"Код подтвержден"}, status=status.HTTP_200_OK)
    

class ResetPasswordView(APIView):
    def post(self, request):
        serializer = ResetOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        code = serializer.validated_data['code']
        new_password = serializer.validated_data['new_password']

        otp = OTPCode.objects.filter(email=email, code=code).first()

        if otp is None:
            return Response({"error":"Код не совпадает"}, status=status.HTTP_401_UNAUTHORIZED)
        
        if otp.is_expired:
            otp.delete()
            return Response({"error":"Код истек"})
        
        try:
            user = User.odjects.get(email=email)
        except User.DoesNotExist:
            return Response({"error":"Пользевотель не найден"}, status=status.HTTP_401_UNAUTHORIZED)
        
        user.set_password(new_password)
        user.save()

        otp.delete()
        
        return Response({"message":"Пароль изменен"}, status=status.HTTP_200_OK)
    

 
class SendRegisterOTPCodeView(APIView):
    def post(self, request):
        serializer = SendRegisterOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception = True)

        email = serializer.validated_data['email']
        
        OTPCode.objects.filter(email=email).delete()

        code = str(random.randint(100000,999999))

        OTPCode.objects.create(
            email=email,
            code=code,
            perpose="Register",
            expire_at=timezone.now + timedelta(minutes=5)
        )

        send_mail(
            subject='Ваш код отправлен',
            message=f'вот ваш {code}',
            from_email='m92315496@gmail.com',
            recipient_list=[email]
        )
        return Response({"message": "Ваш код полетел"})
    

class VerifyRegisterOTPView(APIView):
    def post(self, request):
        serializer = VerifyRegisterOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        code = serializer.validated_data['code']

        otp = OTPCode.objects.filter(email=email, code=code, perpose="Register").first()

        if otp is None:
            return Response({"error":"Сначала запросите пароль"}, status=status.HTTP_401_UNAUTHORIZED)
        
        if otp.is_expired:
            otp.delete()
            return Response({"error":"Код истек"}, status=status.HTTP_400_BAD_REQUEST)
        
        return Response({"message":"Код подтвержден"}, status=status.HTTP_200_OK)


class RegisterView(APIView):
    def post(self, request):
        serializer = ResetOTPSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        code = serializer.validated_data['code']
        password = serializer.validated_data['password']

        otp = OTPCode.objects.filter(email=email, code=code, perpose="Register").first()

        if otp is None:
            return Response({'error': 'Сначала запросите код'}, status=status.HTTP_401_UNAUTHORIZED)

        
        user = User.objects.filter(email=email).first()

        if user is not None:
            return Response({"error":"Такой Пользователь уже есть"})
        
        user = User.objects.create(email=email,password=password)
        Token.objects.create(user=user)

        otp.delete()

        return Response({'message': 'Добро пожаловать'}, status=status.HTTP_200_OK)
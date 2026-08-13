from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers 
from rest_framework.authtoken.models import Token
from .models import User

class LoginSerializers(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    
    def validate(self, attrs):
        print(attrs)
        user = authenticate(email=attrs['email'],password=attrs['password'])
        
        if not user:
            raise serializers.ValidationError('not have email or password')
        
        token, _ = Token.objects.get_or_create(user=user)
        return{'token': token.key, 'email': user.email}
               

class RegisterSerializers(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password] )
    password2 = serializers.CharField(write_only=True)

    class Meta:
        Model = User 
        fields = ('email', 'phone_number', 'avatar', 'date_of_birth' , 'password', 'password2' ,'first_name', 'last_name')

    def validate(self, attrs):
        if not attrs.get('password') == attrs.get('password2'):
            raise serializers.ValidationError("Пароли не совпадают")
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.object.create(**validated_data)
        Token.objects.create(user=user)
        return validated_data
    

class ProfileSerializers(serializers.ModelSerializer):
    class Meta:
        Model = User
        fields = ('email','phone_number', 'avatar', 'first_name', 'last_name')
        read_only_fields = ('email',)


class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True)
    new_password =  serializers.CharField(write_only=True, validators=[validate_password])

    def validate(self, attrs: dict):
        user = self.context['request'].user
        if not user.check_password(attrs.get("old_password")):
            raise serializers.ValidationError("Старый пароль неверен")
        if attrs.get("old_password") == attrs.get("new_password"):
            raise serializers.ValidationError("Новый пароль не должен совпадать со старым")
        
        return attrs
    
    def save(self, **kwargs):
        user:User = self.context['request'].user
        user.set_password(self.validated_data["new_password"])
        user.save()
        return user


class DeactivateSerializer(serializers.ModelSerializer):
    confirm = serializers.BooleanField()


class SendOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()


class VerifyOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField(min_length=6,max_length=6)


class ResetOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField(min_length=6,max_length=6)
    new_password = serializers.CharField(min_length=8)


class SendRegisterOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()


class VerifyRegisterOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField(min_length=6,max_length=6)


class RegisterOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField(min_length=6,max_length=6)
    password = serializers.CharField(min_length=8)
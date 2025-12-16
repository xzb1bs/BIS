from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.contrib.auth import authenticate, get_user_model
from rest_framework.authtoken.models import Token
from .serializers import RegisterSerializer, LoginSerializer, UserSerializer
from domain.models import Users as DomainUser

User = get_user_model()


@api_view(['GET'])
@permission_classes([AllowAny])
def health_check(request):
    """Health check endpoint"""
    return Response({'status': 'ok'})


@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    serializer = RegisterSerializer(data=request.data)
    
    if serializer.is_valid():
        user = serializer.save()
        try:
            DomainUser.objects.update_or_create(
                email=user.email,
                defaults={
                    'name': serializer.validated_data.get('name', ''),
                    'gender': serializer.validated_data.get('gender'),
                    'age': serializer.validated_data.get('age'),
                    'location': serializer.validated_data.get('location'),
                }
            )
        except Exception:
            pass
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'message': 'Пользователь успешно зарегистрирован'
        }, status=status.HTTP_201_CREATED)
    
    errors = {}
    for field, error_list in serializer.errors.items():
        if isinstance(error_list, list):
            errors[field] = error_list[0] if error_list else 'Ошибка валидации'
        else:
            errors[field] = str(error_list)
    
    error_message = '; '.join([f"{k}: {v}" for k, v in errors.items()])
    return Response({
        'status': 'error',
        'detail': error_message or 'Ошибка регистрации'
    }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    serializer = LoginSerializer(data=request.data)
    
    if not serializer.is_valid():
        return Response({
            'status': 'error',
            'detail': 'Неверный формат данных'
        }, status=status.HTTP_400_BAD_REQUEST)
    
    email = serializer.validated_data['email']
    password = serializer.validated_data['password']
    
    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        return Response({
            'status': 'error',
            'detail': 'Неверный email или пароль'
        }, status=status.HTTP_401_UNAUTHORIZED)
    
    user = authenticate(username=user.username, password=password)
    
    if user is not None:
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'message': 'Вход выполнен успешно',
            'token': token.key
        }, status=status.HTTP_200_OK)
    else:
        return Response({
            'status': 'error',
            'detail': 'Неверный email или пароль'
        }, status=status.HTTP_401_UNAUTHORIZED)


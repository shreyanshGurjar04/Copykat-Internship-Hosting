from django.db.models import Count
from rest_framework.response import Response
from rest_framework import status

from .models import * 
from .serializers import * 
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

@api_view(["POST"])
@permission_classes([AllowAny])
def create_student(request):
    serializer = StudentSerializer(data = request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=201)
    
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET"])
def get_students(request):
    students = Student.objects.all()
    serializer = StudentSerializer(students, many=True)

    return Response(serializer.data)

@api_view(["GET"])
def order_student(request):
    students = Student.objects.order_by('-enrolled_at')
    serializer = StudentSerializer(students, many=True)

    return Response(serializer.data)

@api_view(["GET"])
def get_student(request,iu_number):
    try:
        student = Student.objects.get(iu_number=iu_number)

    except Student.DoesNotExist:
        return Response({"error":"Student Exist nhi karta Sahi IU Dalo"},
                        status=status.HTTP_404_NOT_FOUND)
    
    serializer = StudentSerializer(student)

    return Response(serializer.data)

@api_view(["PUT"])
def update_student(request, iu_number):
    try:
        student = Student.objects.get(iu_number=iu_number)

    except Student.DoesNotExist:
        return Response({"error":"Student Exist nhi karta Sahi ID Dalo"},
                        status=status.HTTP_404_NOT_FOUND)

    serializer = StudentSerializer(student,data=request.data,partial=True)

    if serializer.is_valid():
        serializer.save()
        
        return Response(serializer.data)
    
    return Response({"error":"IU number sahi dala karo"})

@api_view(["DELETE"])
def delete_student(request,iu_number):
    deleted , _ = Student.objects.filter(iu_number=iu_number).delete()

    if deleted:
        return Response({"message":f"Student with {iu_number} deleted"})
    
    return Response ({"error":"Student Not found"},status=status.HTTP_404_NOT_FOUND)

    
@api_view(["GET"])
def student_count(request):
    total = Student.objects.aggregate(total_Number = Count("id"))

    return Response(total)


@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
        return Response({"error":"Username aur password dono dalo"},status=status.HTTP_400_BAD_REQUEST)

    user = authenticate(username=username,password=password)

    if user is None:
        return Response({"error":"User doesnt Exist"},status=status.HTTP_401_UNAUTHORIZED)
    
    refresh = RefreshToken.for_user(user)

    return Response({
        "refresh":str(refresh),
        "access":str(refresh.access_token),
        "username":user.username
    },status=status.HTTP_200_OK)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_view(request):
    try:
        refresh_token= request.data.get("refresh")

        if not refresh_token:
            return Response({"error":"Refresh Token Dalo"},status=status.HTTP_400_BAD_REQUEST)
        
        token=RefreshToken(refresh_token)
        token.blacklist()

        return Response({"message":"Logout Successfully"},status=status.HTTP_200_OK)
    
    except Exception:
        return Response({"error":"Invalid or Token Expired"},status=status.HTTP_400_BAD_REQUEST)

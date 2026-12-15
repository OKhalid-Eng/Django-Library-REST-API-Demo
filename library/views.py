from django.http.response import JsonResponse
from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema  
from .models import Member, Book, Borrowing
from .serializers import MemberSerializer, BookSerializer, BorrowingSerializer

# ==========================================
# 1. Basic Function-Based Views (FBV)
# ==========================================
def get_all_members(request):
    data = Member.objects.all()
    return JsonResponse({'members': list(data.values())})

def get_all_books(request):
    data = Book.objects.all()
    return JsonResponse({'books': list(data.values())})

def get_all_borrowings(request):
    data = Borrowing.objects.all()
    return JsonResponse({'borrowings': list(data.values())})

def get_unpaid_borrowings(request):
    data = Borrowing.objects.filter(is_paid=False)
    return JsonResponse({'unpaid_borrowings': list(data.values())})

# ==========================================
# 2. DRF Function-Based Views (@api_view)
# ==========================================
@extend_schema(tags=['Members (FBV)'])
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_member_by_name(request, name):
    members = Member.objects.filter(name__icontains=name)
    serializer = MemberSerializer(members, many=True)
    return Response(serializer.data)

@extend_schema(tags=['Members (FBV)'])
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def fbv_members(request):
    if request.method == 'GET':
        members = Member.objects.all()
        serializer = MemberSerializer(members, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = MemberSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@extend_schema(tags=['Members (FBV)'])
@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def fbv_member_detail(request, pk):
    try:
        member = Member.objects.get(pk=pk)
    except Member.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = MemberSerializer(member)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = MemberSerializer(member, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        member.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

# ==========================================
# 3. ViewSets (Full CRUD + Token Auth)
# ==========================================
@extend_schema(tags=['Members'])
class MemberViewSet(viewsets.ModelViewSet):
    queryset = Member.objects.all()
    serializer_class = MemberSerializer
    permission_classes = [IsAuthenticated]

@extend_schema(tags=['Books'])
class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated]

@extend_schema(tags=['Borrowings'])
class BorrowingViewSet(viewsets.ModelViewSet):
    queryset = Borrowing.objects.all()
    serializer_class = BorrowingSerializer
    permission_classes = [IsAuthenticated]
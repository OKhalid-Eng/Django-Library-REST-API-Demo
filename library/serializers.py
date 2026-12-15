from rest_framework import serializers
from .models import Member, Book, Borrowing

class BorrowingSerializer(serializers.ModelSerializer):
    member_name = serializers.ReadOnlyField(source='member.name')
    book_title = serializers.ReadOnlyField(source='book.title')

    class Meta:
        model = Borrowing
        fields = ['id', 'member', 'member_name', 'book', 'book_title', 'is_paid', 'borrow_date']


class MemberSerializer(serializers.ModelSerializer):
    
    borrowings = BorrowingSerializer(many=True, read_only=True)

    class Meta:
        model = Member
        fields = ['id', 'name', 'national_id', 'borrowings']


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'
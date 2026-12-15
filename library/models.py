from django.db import models

# 1. Member Model (Rule 1: Unique National ID)
class Member(models.Model):
    name = models.CharField(max_length=150)
    national_id = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return f"{self.name} - {self.national_id}"


# 2. Book Model (Rule 2: Unique ISBN)
class Book(models.Model):
    title = models.CharField(max_length=200)
    isbn = models.CharField(max_length=20, unique=True)
    borrowing_fee = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"{self.title} ({self.borrowing_fee} EGP)"


# 3. Borrowing Model (Connects Member with Book)
class Borrowing(models.Model):
    # Rule 10: Delete Member deletes borrowings (CASCADE), but Book deletion is PROTECTED if borrowed
    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name="borrowings")
    book = models.ForeignKey(Book, on_delete=models.PROTECT, related_name="borrowings")
    
    # Rule 5 & 6: Starts as unpaid (False)
    is_paid = models.BooleanField(default=False)
    borrow_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Rule 4: A member cannot borrow the exact same book twice simultaneously
        constraints = [
            models.UniqueConstraint(
                fields=["member", "book"], 
                name="unique_member_book_borrowing"
            )
        ]

    @property
    def is_active(self):
        return self.is_paid

    def __str__(self):
        status = "Paid/Issued" if self.is_paid else "Pending Payment"
        return f"{self.member.name} -> {self.book.title} ({status})"
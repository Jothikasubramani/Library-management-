from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from .models import Book, Rent


# HOME PAGE
def home(request):
    return render(request, "home.html")


# BOOK LIST PAGE
def books(request):
    books = Book.objects.all()
    rented = Rent.objects.filter(return_date__isnull=True)
    return render(request, "books.html", {"books": books, "rented": rented})


# RENT BOOK - hybrid (form or one-click guest)
def rent_book(request, book_id, guest="no"):
    book = get_object_or_404(Book, id=book_id)

    if book.status == "Rented":
        return redirect("books")

    if guest == "yes":
        rent = Rent.objects.create(book=book, customer_name="Guest", customer_phone="0000000000")
        book.status = "Rented"
        book.save()
        return redirect("billing", rent.id)

    if request.method == "POST":
        customer_name = request.POST.get("customer_name")
        customer_phone = request.POST.get("customer_phone")
        rent = Rent.objects.create(book=book, customer_name=customer_name, customer_phone=customer_phone)
        book.status = "Rented"
        book.save()
        return redirect("billing", rent.id)

    return render(request, "rent_form.html", {"book": book})


# RETURN BOOK
def return_book(request, rent_id):
    rent = get_object_or_404(Rent, id=rent_id)
    if rent.return_date is None:
        rent.return_date = timezone.now().date()
        rent.save()
        book = rent.book
        book.status = "Available"
        book.save()
    return redirect("billing", rent.id)


# BILLING PAGE
def billing(request, rental_id):
    rent = get_object_or_404(Rent, id=rental_id)
    return render(request, "bill.html", {"rent": rent, "total": rent.return_amount()})

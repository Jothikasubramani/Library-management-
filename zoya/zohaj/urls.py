from django.contrib import admin
from django.urls import path,include
from zohaj import views



urlpatterns = [
    path("", views.home, name="home"),
    path("books/", views.books, name="books"),
    path("rent/<int:book_id>/", views.rent_book, name="rent_book"),
    path("rent/guest/<int:book_id>/", views.rent_book, {"guest": "yes"}, name="rent_guest"),
    path("return/<int:rent_id>/", views.return_book, name="return_book"),
    path("billing/<int:rental_id>/", views.billing, name="billing"),
]

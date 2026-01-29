from django.urls import path
from .views import QuoteListCreateView, QuoteDetailView

urlpatterns = [
    path('quotes/', QuoteListCreateView.as_view()),
    path('quotes/<int:id>/', QuoteDetailView.as_view()),
]

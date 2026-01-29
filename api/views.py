from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Quote
from .serializers import QuoteSerializer

class QuoteListCreateView(APIView):
    # GET all quotes
    def get(self, request):
        quotes = Quote.objects.all()
        serializer = QuoteSerializer(quotes, many=True)
        return Response(serializer.data)

    # POST a new quote
    def post(self, request):
        serializer = QuoteSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class QuoteDetailView(APIView):
    # GET single quote by id
    def get(self, request, id):
        try:
            quote = Quote.objects.get(id=id)
        except Quote.DoesNotExist:
            return Response(
                {"error": "Quote not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = QuoteSerializer(quote)
        return Response(serializer.data)

# Create your views here.

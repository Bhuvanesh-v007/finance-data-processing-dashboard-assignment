from rest_framework import generics, filters
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum
from django_filters.rest_framework import DjangoFilterBackend

from .models import FinancialRecord
from .serializers import FinancialRecordSerializer

class FinancialRecordListCreateView(generics.ListCreateAPIView):
    serializer_class = FinancialRecordSerializer
    permission_classes = [IsAuthenticated]

    queryset = FinancialRecord.objects.all()

    filter_backends = [DjangoFilterBackend,filters.SearchFilter,filters.OrderingFilter]
    filterset_fields = ['category', 'transaction_type', 'transaction_date']

    search_fields = ['category','description']
    ordering_fields = ['amount','transaction_date','created_at']
    ordering = ['-created_at']
    # -created_at means:newest records first Minus - means descending order


    # generics helps us create APIs quickly without writing too much code
    def get_queryset(self):
        return FinancialRecord.objects.filter(user = self.request.user)
    
    def perform_create(self, serializer):
       serializer.save(user = self.request.user)


class FinancialRecordDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = FinancialRecordSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return FinancialRecord.objects.filter(user = self.request.user)
    

class FinancialSummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self,request):
        records = FinancialRecord.objects.filter(user = request.user)

        total_income = records.filter(
            transaction_type ='income'
        ).aggregate(total = Sum('amount'))['total'] or 0

        total_expense = records.filter(
            transaction_type = 'expense'
        ).aggregate(total = Sum('amount'))['total'] or 0

        balance = total_income - total_expense
        
        return Response({
            'total_income': total_income,
            'total_expense': total_expense,
            'balance': balance
        })
from django.contrib import admin
from .models import FinancialRecord

# Register your models here.
@admin.register(FinancialRecord)
class FinacialRecordAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'category',
        'amount',
        'transaction_type',
        'transaction_date',
        'created_at',
    )
    
    list_filter = ('transaction_type','category','transaction_date')
    search_fields = ('user__username', 'category', 'description')
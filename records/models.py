from django.db import models
from django.conf import settings

# Create your models here.
class FinancialRecord(models.Model):
    TRANSACTION_TYPES = (
        ('income','Income'),('expense','Expense'),
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete = models.CASCADE,
        related_name = 'financial_records'    
    )
    
    category = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=12,decimal_places=2)
    transaction_type = models.CharField(max_length=10,choices=TRANSACTION_TYPES)
    transaction_date = models.DateField()
    description = models.TextField(blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.category} - {self.amount}"
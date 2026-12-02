from django.db import models
from userauths.models import User
from account.models import Account
from shortuuid.django_fields import ShortUUIDField
from decimal import Decimal
from django.db import models
import shortuuid



TRANSACTION_TYPE = (
    ('transfer','Transfer'),
    ('recieved','Recieved'),
    ('withdraw','Withdraw'),
    ('refund','Refund'),
    ('request', 'Payment Request'),
    ('none', 'None')
)


TRANSACTION_STATUS = (
    ('failed', 'failed'),
    ('completed', 'completed'),
    ('pending', 'pending'),
    ('processing', 'processing'),
    ('request_sent', 'Request Sent'),
    ('request_processing', 'Request Processing'),
    ('request_settled', 'Requested Settled'),

)

CARD_TYPE = (
    ('master','master'),
    ('verve','verve'),
    ('visa','visa'),
)


def generate_transaction_id():
    prefix = "TXN"
    uid = shortuuid.ShortUUID().random(length=7)  # 7 + 3 = 10 total
    return f"{prefix}{uid}"

# Create your models here.
class Transaction(models.Model):
    transaction_id = models.CharField(max_length=10, unique=True, default=generate_transaction_id, editable=False)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='user')
    amount = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    description = models.CharField(max_length=100, null=True, blank=True)
    reciever = models.ForeignKey(User,on_delete=models.SET_NULL, null=True, related_name='reciever')
    sender = models.ForeignKey(User,on_delete=models.SET_NULL, null=True, related_name='sender')
    reciever_account = models.ForeignKey(Account,on_delete=models.SET_NULL, null=True, related_name='reciever_account')
    sender_account = models.ForeignKey(Account,on_delete=models.SET_NULL, null=True, related_name='sender_account')
    status = models.CharField(choices=TRANSACTION_STATUS, max_length=100, default='pending')
    transaction_type = models.CharField(choices=TRANSACTION_TYPE, max_length=100, default='None')
    date = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now_add=False, null=True, blank=True)
    
    
    
    
    def __str__(self):
        try:
            return f'{self.user}'
        except:
            return f'transaction'
    
    
    
   
def generate_card_id():
    prefix = "CARD"
    # Create a local ShortUUID instance with numeric-only alphabet
    su = shortuuid.ShortUUID(alphabet="0123456789")
    uid = su.random(length=7)
    return f"{prefix}{uid}"
   
   
    
class CreditCard(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    card_id = models.CharField(max_length=10, unique=True, default=generate_card_id)
    
    name = models.CharField(max_length=100)
    number = models.IntegerField()
    month = models.IntegerField()
    year = models.IntegerField()
    cvv = models.IntegerField()
    
    amount = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))
    
    card_type = models.CharField(choices=CARD_TYPE, max_length=20, default='master')
    card_status = models.BooleanField(default=True)
    
    date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f'{self.user}'
    
    

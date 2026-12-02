from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from core.models import CreditCard
from account.models import Account
from decimal import Decimal



def card_detail(request, card_id):
    account = Account.objects.get(user=request.user)
    credit_card = CreditCard.objects.get(card_id=card_id, user=request.user)
    
    context = {
        'account':account,
        'credit_card':credit_card
    }
    return render(request, 'credit_card/card-detail.html',context)



def fund_credit_card(request, card_id):
    credit_card = CreditCard.objects.get(card_id=card_id, user=request.user)
    account = request.user.account
    
    if request.method == 'POST':
        amount = request.POST.get('funding_amount')
        
        if Decimal(amount) <= account.account_balance:
            account.account_balance -= Decimal(amount)
            account.save()
            
            credit_card.amount += Decimal(amount)
            credit_card.save()
            
            messages.success(request, 'Funding Successful')
            return redirect('core:card-details', credit_card.card_id)
        else:
            messages.warning(request, 'Insufficient Fund')
            return redirect('core:card-details', credit_card.card_id)
    else:    
        messages.warning(request, 'Error occured try again later')
        return redirect('account:dashboard')




def delete_card(request, card_id):
    credit_card = CreditCard.objects.get(card_id=card_id, user=request.user)
    
    account = request.user.account
    
    if credit_card.amount > 0:
        account.account_balance += credit_card.amount
        account.save()
        
        credit_card.delete()
        messages.success(request, 'Card Deleted Successfully')
        return redirect('account:dashboard')
    
    credit_card.delete()
    messages.success(request, 'Card Deleted Successfully')
    return redirect('account:dashboard')          
            
    
    
def withdraw_fund(request, card_id):
    credit_card = CreditCard.objects.get(card_id=card_id, user=request.user)
    account = request.user.account
    
    if request.method == 'POST':
        amount = request.POST.get('amount')
        
        if Decimal(amount) <= credit_card.amount:
            credit_card.amount -= Decimal(amount)
            credit_card.save()
            
            account.account_balance += Decimal(amount)
            account.save()
            
            messages.success(request, 'Withdrawal Successful')
            return redirect('core:card-details', credit_card.card_id)
        else:
            messages.warning(request, 'Insufficient Fund')
            return redirect('core:card-details', credit_card.card_id)
    else:    
        messages.warning(request, 'Error occured try again later')
        return redirect('account:dashboard')
    
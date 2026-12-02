from django.shortcuts import render, redirect
from account.models import KYC, Account
from account.forms import KYCForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from core.forms import CreditCardForm
from core.models import CreditCard



@login_required
def account(request):
    try:
        kyc = KYC.objects.get(user=request.user)
    except:
        messages.warning(request, 'You need to submit your kyc')
        return redirect('account')
    
    account = Account.objects.get(user=request.user)
    
    context = {
        "kyc":kyc,
        "account":account
    }
    return render(request, 'account/account.html',context)




@login_required
def kyc_registration(request):
    user = request.user
    account = Account.objects.get(user=user)
    
    try:
        kyc = KYC.objects.get(user=user)
    except:
        kyc = None
        
    if request.method == "POST":
        form = KYCForm(request.POST, request.FILES, instance=kyc)
        if form.is_valid():
            new_form = form.save(commit=False)
            new_form.user = user
            new_form.account = account
            new_form.save()
            messages.success(request, "KYC form submitted successfully, in review now.")
            return redirect('account:kyc-reg')

    else:
        form = KYCForm(instance=kyc)
    context = {
        'account':account,
        'form': form,
        'kyc':kyc,
        
    }
    return render(request, 'account/kyc-form.html', context)


@login_required
def dashboard(request):
    try:
        kyc = KYC.objects.get(user=request.user)
    except:
        messages.warning(request, 'You need to submit your kyc')
        return redirect('account:kyc-reg')
    
    account = Account.objects.get(user=request.user)
    credit_card = CreditCard.objects.filter(user=request.user)
    
    if request.method == 'POST':
        form =CreditCardForm(request.POST)
        if form.is_valid():
            new_form = form.save(commit=False)
            new_form.user = request.user
            new_form.save()
            
            card_id = new_form.card_id
            messages.success(request, 'Card Added Successfully')
            return redirect('account:dashboard')
    else:
        form = CreditCardForm()
    
    context = {
        "kyc":kyc,
        "account":account,
        'form':form,
        'credit_card':credit_card
    }
    return render(request, 'account/dashboard.html', context)






def deleteAccount(request):
    user = request.user
    account = Account.objects.get(user=user)
    
    account.user.delete()
    messages.success(request, 'Account Deleted Successfully')
    return redirect('userauths:sign-up')
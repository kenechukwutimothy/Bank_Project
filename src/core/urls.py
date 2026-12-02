from django.urls import path
from core import views
from core import transfer
from core import transaction
from core import payment_request, credit_card

app_name = 'core'

urlpatterns = [
    path('', views.index_view, name='index'),
    
    # transfer
    path('search-account/',transfer.search_user_account_number, name='search-account'),
    path('amount-transfer/<account_number>/',transfer.AmountTransfer, name='amount-transfer'),
    path('amount-transfer-process/<account_number>/',transfer.AmountTransferProcess, name='amount-transfer-process'),
    path('transfer-confirmation/<account_number>/<transaction_id>/',transfer.TransferConfirmation, name='transfer-confirmation'),
    path('transfer-process/<account_number>/<transaction_id>/',transfer.TransferProcess, name='transfer-process'),
    path('transfer-completed/<account_number>/<transaction_id>/',transfer.TransferCompleted, name='transfer-completed'), 
    
    # transaction
    path('transactions/',transaction.transaction_list, name='transactions'),
    path('transaction-detail/<transaction_id>/',transaction.transaction_detail, name='transaction-detail'),
    
    # payment Request
    path('request-search-account/',payment_request.searchuserrequest, name='request-search-account'),
    path('amount-request/<account_number>/',payment_request.AmountRequest, name='amount-request'),
    path('amount-request-process/<account_number>/',payment_request.AmountRequestProcess, name='amount-request-process'),
    path('amount-request-confirmation/<account_number>/<transaction_id>/',payment_request.AmountRequestConfirmation, name='amount-request-confirmation'),
    path('amount-request-final-process/<account_number>/<transaction_id>/',payment_request.AmountRequestFinalProcess, name='amount-request-final-process'), # type: ignore
    path('amount-request-completed/<account_number>/<transaction_id>/',payment_request.RequestCompleted, name='amount-request-completed'), # type: ignore
    
    
    # Request Settlement
    path('settlement-confirmation/<account_number>/<transaction_id>/',payment_request.SettlementConfirmation, name='settlement-confirmation'), # type: ignore
    path('settlement-processing/<account_number>/<transaction_id>/',payment_request.SettlementProcessing, name='settlement-processing'), # type: ignore
    path('settlement-completed/<account_number>/<transaction_id>/',payment_request.SettlementCompleted, name='settlement-completed'), # type: ignore
    path('delete-request/<account_number>/<transaction_id>/',payment_request.DeletePaymentRequest, name='delete-request'), # type: ignore
    
    
    
    # credit card
    path('card/<card_id>/',credit_card.card_detail, name='card-details'), # type: ignore
    path('fund-credit-card/<card_id>/',credit_card.fund_credit_card, name='fund-credit-card'), # type: ignore
    path('delete-credit-card/<card_id>/',credit_card.delete_card, name='delete-credit-card'), # type: ignore
    path('withdraw-credit-card/<card_id>/',credit_card.withdraw_fund, name='withdraw-credit-card'), # type: ignore
    
    
    
    
    
    
    
    
    
    
    
    
]

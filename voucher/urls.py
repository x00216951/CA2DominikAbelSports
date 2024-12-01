from django.urls import path
from . import views

app_name = 'voucher'

urlpatterns = [
    path('apply/', views.voucher_apply, name='apply'),
    path('new/', views.VoucherCreateView.as_view(), name='voucher_new'),
    path('edit/<int:pk>/', views.VoucherUpdateView.as_view(), name='voucher_edit'),
    path('delete/<int:pk>/', views.VoucherDeleteView.as_view(), name='voucher_delete'),
    path('', views.VoucherListView.as_view(), name='voucher_list'),
]
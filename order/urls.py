from django.urls import path
from . import views

app_name = 'order'

urlpatterns = [
    path('thanks/<int:order_id>/', views.thankyoupage, name='thankyou'),
    path('history/', views.orderHistory.as_view(), name="order_history"),
    path('<int:order_id>/', views.orderDetail.as_view(),name='order_detail'),
]
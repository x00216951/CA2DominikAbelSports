from django.urls import path
from . import views

app_name = 'store'

urlpatterns = [
    path('', views.store, name="store"),
    path('product/<uuid:id>/', views.product_detail, name='product_detail'),
    path('product/new', views.ProductCreateView.as_view(), name="new_product"),
    path('product/edit/<uuid:id>/', views.ProductUpdateView.as_view(), name='product_edit'),
    path('product/delete/<uuid:id>/', views.ProductDeleteView.as_view(), name='product_delete'),

]
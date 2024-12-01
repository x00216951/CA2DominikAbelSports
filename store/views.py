from django.shortcuts import render
from django.urls import reverse_lazy
from .models import *
from django.shortcuts import get_object_or_404
from django.views.generic import CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

# Create your views here.
def store(request):
    products = Product.objects.all()
    context = {'products' : products}
    return render(request, 'store/store.html', context)

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'store/product_detail.html', {'product': product})

class ProductCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Product
    template_name = 'new_product.html'
    fields = ('name', 'team', 'price', 'stock', 'description', 'image', 'available')

    def test_func(self):
        return self.request.user.is_staff

class ProductUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Product
    fields = ('name', 'team', 'price', 'stock', 'description', 'image', 'available')
    template_name = 'product_edit.html'
    slug_field = 'id'
    slug_url_kwarg = 'id'

    def test_func(self):
       return self.request.user.is_staff

class ProductDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Product
    template_name = 'product_delete.html'
    success_url = reverse_lazy('store:store')
    slug_field = 'id'
    slug_url_kwarg = 'id'

    def test_func(self):
        return self.request.user.is_staff

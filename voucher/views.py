from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.utils import timezone
from django.views.decorators.http import require_POST
from .models import Voucher
from .forms import VoucherApplyForm
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin



def voucher_apply(request):
    now = timezone.now()
    form = VoucherApplyForm(request.POST)
    if form.is_valid():
        code = form.cleaned_data['code']
        try:
            voucher = Voucher.objects.get(code__iexact=code, valid_from__lte=now, valid_to__gte=now, active=True)
            request.session['voucher_id'] = voucher.id
        except Voucher.DoesNotExist:
            request.session['voucher_id'] = None
    return redirect('cart:cart_detail')

class VoucherCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Voucher
    template_name = 'voucher_new.html'
    success_url = reverse_lazy('manager')
    fields = ('code', 'valid_from', 'valid_to', 'discount', 'active')

    def test_func(self):
        return self.request.user.is_staff

class VoucherUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Voucher
    template_name = 'voucher_edit.html'
    success_url = reverse_lazy('manager')
    fields = ('code', 'valid_from', 'valid_to', 'discount', 'active')

    def test_func(self):
        return self.request.user.is_staff

class VoucherDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Voucher
    template_name = 'voucher_delete.html'
    success_url = reverse_lazy('manager')

    def test_func(self):
        return self.request.user.is_staff

class VoucherListView(LoginRequiredMixin, UserPassesTestMixin, ListView):
    model = Voucher
    template_name = 'voucher_list.html'
    context_object_name = 'voucher_list'

    def test_func(self):
        return self.request.user.is_staff


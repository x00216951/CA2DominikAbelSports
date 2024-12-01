from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DetailView
from .forms import CustomUserCreationForm
from .models import Profile
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.

class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'

class ProfileCreateView(LoginRequiredMixin, CreateView):
    model = Profile
    template_name = 'registration/create_profile.html'
    fields = ['date_of_birth', 'fav_teams']
    
    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class ProfileEditView(LoginRequiredMixin, UpdateView):
    model = Profile
    template_name = 'registration/edit_profile.html'
    fields = ['date_of_birth', 'fav_teams']

class ProfilePageView(LoginRequiredMixin, DetailView):
    model = Profile
    template_name = 'registration/user_profile.html'
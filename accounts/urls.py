from django.urls import path
from .views import ProfilePageView, SignUpView, ProfileEditView, ProfileCreateView, ManagerPageView


urlpatterns = [
    path('signup/', SignUpView.as_view(), name='signup'),
    path('edit_profile/<int:pk>/', ProfileEditView.as_view(), name='edit_profile'),
    path('profile/<int:pk>/', ProfilePageView.as_view(), name='show_profile'),
    path('profile/new/', ProfileCreateView.as_view(), name='create_profile'),
    path('manager/', ManagerPageView.as_view(), name='manager'),
]
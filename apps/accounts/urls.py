from django.urls import path
from . import views, cb_views


urlpatterns = [
    path('login/', views.custom_login, name='auth_login'),
    path('registr/', views.custom_register),
    path('profile/', views.profile),
    path('change-password/', views.change_password),
    path('logout/', views.logout),
    path('deactivate/', views.deactivate),
    # -----
    path('otp-send-register/', cb_views.SendRegisterOTPCodeView.as_view()),
    path('otp-verify-register/', cb_views.VerifyRegisterOTPView.as_view()),
    path("otp-register/", cb_views.RegisterView.as_view()),
]
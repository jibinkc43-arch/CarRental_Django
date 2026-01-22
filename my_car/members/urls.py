from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('pricing/', views.pricing, name='pricing'),
    path('about/', views.about, name='about'),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('user_home/', views.user_home, name='user_home'),
    path('admin-login/', views.admin_login, name='admin_login'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    
    path('car/', views.car_page, name='car'),
    path('car/list/', views.car_list, name='car_list'),
    
    path('admin/add-car/', views.admin_add_car, name='admin_add_car'),
    
    # ⭐ Add this line:
    path('admin/edit-car/<int:id>/', views.admin_edit_car, name='admin_edit_car'),
    
    path('car/book/<int:car_id>/', views.car_booking, name='car_booking'),
    path('payment/<int:car_id>/', views.payment_page, name="payment_page"),
    path("confirm-payment/<int:car_id>/", views.confirm_payment, name="confirm_payment"),
    path("admin-bookings/", views.admin_bookings, name="admin_bookings"),
    
    path('admin/delete_car/<int:car_id>/', views.admin_delete_car, name='admin_delete_car'),
    path('payment-report/', views.payment_report, name='payment_report'),

]

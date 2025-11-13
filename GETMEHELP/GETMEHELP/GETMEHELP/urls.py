"""GETMEHELP URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from APP import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.loginn),
    path('login_post',views.login_post),
    path('forgot_otp',views.forgot_otp),
    path('forgot_otp_post',views.forgot_otp_post),
    path('forgot_email',views.forgot_email),
    path('forgot_email_post',views.forgot_email_post),
    path('forgot_change',views.forgot_change),
    path('forgot_change_post',views.forgot_change_post),
    path('addfuelprice',views.addfuelprice),
    path('addfuelprice_post',views.addfuelprice_post),
    path('viewfuelprice', views.viewfuelprice),
    # path('edit_fuelprice', views.edit_fuelprice),
    # path('edit_fuelprice_post', views.edit_fuelprice_post),
    path('remove_fuelprice/<id>', views.remove_fuelprice),
    path('addproduct',views.addproduct),
    path('addproduct_post',views.addproduct_post),
    path('viewproduct', views.viewproduct),
    path('remove_product/<id>',views.remove_product),
    path('homepage',views.homepage),
    path('change_passw_Admin',views.change_passw_Admin),
    path('change_passw_Admin_post',views.change_passw_Admin_post),
    path('viewverifyshopfuelproviderhospitalmechanical',views.viewverifyshopfuelproviderhospitalmechanical),
    path('viewfeedback',views.viewfeedback),
    path('viewreview',views.viewreview),
    path('viewverifiedshopfuelproviderhospitalmechanical',views.viewverifiedshopfuelproviderhospitalmechanical),
    path('viewuser',views.viewuser),


    path('shopaddproduct',views.shopaddproduct),
    path('shopaddproduct_post',views.shopaddproduct_post),
    path('shopchange_password',views.shopchange_password),
    path('shopchange_password_post',views.shopchange_password_post),
    path('shoporder_history',views.shoporder_history),
    path('shoporder_history-post',views.shoporder_history_post),
    path('shopregister',views.shopregister),
    path('shopregister_post',views.shopregister_post),
    path('shopshop_home',views.shopshop_home),
    path('shopupdate_product',views.shopupdate_product),
    path('shopupdate_product_post',views.shopupdate_product),
    path('shopshopview_Products',views.shopshopview_Products),
    path('shopviewproducts',views.shopviewproducts),
    path('shopview_review',views.shopview_review),
    path('shopviewordersandorderedproducts',views.shopviewordersandorderedproducts)
]

urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
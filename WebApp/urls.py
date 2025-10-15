from django.urls import path
from WebApp import views

urlpatterns=[
    path('',views.home_page,name="Home"),
    path('Products/',views.products_page,name="Products"),
    path('single_product/<int:productid>/',views.single_product_page,name="single_product"),
    path('filtered_product/<cat_name>/',views.filtered_product_page,name="filtered_product"),
    path('User_Registration/',views.user_registration_page,name="User_Registration"),
    path('save_user_registration_page/',views.save_user_registration_page,name="save_user_registration_page"),
    path('user_login/',views.user_login,name="user_login"),
    path('user_logout/',views.user_logout,name="user_logout"),
    path('contact_page/',views.contact_page,name="contact_page"),
    path('save_contact_page/',views.save_contact_page,name="save_contact_page"),
    path('cart_page/',views.cart_page,name="cart_page"),
    path('save_to_cart/',views.save_to_cart,name="save_to_cart"),
    path('update_cart_quantity/<int:item_id>/',views.update_cart_quantity,name="update_cart_quantity"),
    path('delete_cart_item/<int:item_id>',views.delete_cart_item,name="delete_cart_item"),
    path('checkout_page/',views.checkout_page,name="checkout_page"),
    path('save_checkout_page/',views.save_checkout_page,name="save_checkout_page"),
    path('payment_page/',views.payment_page,name="payment_page")
]
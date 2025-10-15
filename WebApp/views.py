from django.shortcuts import render,redirect
from AdminApp.models import categoryDB,productDB
from WebApp.models import registerationDB,contactDB,cartDB,checkoutDB
from django.contrib import messages
from WebApp.decorators import session_login_required
import razorpay
# Create your views here.
def home_page(request):
    categories=categoryDB.objects.all()
    cart_total=0 #to store value
    username=request.session.get('Username')
    if username:
        cart_total=cartDB.objects.filter(Username=username).count()
    # data=cartDB.objects.filter(Username=request.session['Username'])
    return render(request,"Home.html",{'categories':categories,'cart_total':cart_total})
def products_page(request):
    product=productDB.objects.all()
    categories=categoryDB.objects.all()
    cart_total = 0  # to store value
    username = request.session.get('Username')
    if username:
        cart_total = cartDB.objects.filter(Username=username).count()
    return render(request,"Products_Page.html",{'product':product,'categories':categories,'cart_total':cart_total})
def single_product_page(request,productid):
    product=productDB.objects.get(id=productid)
    cart_total = 0  # to store value
    username = request.session.get('Username')
    if username:
        cart_total = cartDB.objects.filter(Username=username).count()
    return render(request,"Single_Product_Page.html",{'product':product,'cart_total':cart_total})
def filtered_product_page(request,cat_name):
    product=productDB.objects.filter(CategoryName=cat_name)
    cart_total = 0  # to store value
    username = request.session.get('Username')
    if username:
        cart_total = cartDB.objects.filter(Username=username).count()
    return render(request,"Filtered_Product_Page.html",{'product':product,'cart_total':cart_total})
def user_registration_page(request):
    return render(request,"User_Registration_Page.html")
def save_user_registration_page(request):
    if request.method == "POST":
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirmpassword')
        register=registerationDB(Username=username,Email=email,Password=password,Confirm_Password=confirm_password)
        if registerationDB.objects.filter(Username=username).exists():
            messages.error(request, "Username Already Exist.")
            return redirect(user_registration_page)
        elif registerationDB.objects.filter(Email=email).exists():
            messages.error(request, "Email Already Exist.")
        register.save()
        return redirect(user_registration_page)
def user_login(request):
    if request.method == "POST":
        uname=request.POST.get('username')
        pswd=request.POST.get('password')
        if registerationDB.objects.filter(Username=uname,Password=pswd).exists():
            request.session['Username']=uname
            request.session['Password']=pswd
            return redirect(home_page)
        else:
            return redirect(user_registration_page)
    else:
        return redirect(user_registration_page)
def user_logout(request):
    del request.session['Username']
    del request.session['Password']
    return redirect(home_page)
def contact_page(request):
    cart_total = 0  # to store value
    username = request.session.get('Username')
    if username:
        cart_total = cartDB.objects.filter(Username=username).count()
    return render(request,"Contact_Page.html",{'cart_total':cart_total})
def save_contact_page(request):
    if request.method == "POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        subject=request.POST.get('subject')
        message=request.POST.get('message')
        contact=contactDB(Name=name,Email=email,Subject=subject,Message=message)
        contact.save()
        return redirect(contact_page)
def cart_page(request):
    data=cartDB.objects.filter(Username=request.session['Username'])
    sub_total=0
    shipping=0
    total_amount=0
    data=cartDB.objects.filter(Username=request.session['Username'])
    for i in data:
        sub_total += i.Total_Price
        if sub_total > 500 :
            shipping = 50
        else:
            shipping = 100
        total_amount = sub_total + shipping
    return render(request,"Cart_Page.html",{'data':data,'sub_total':sub_total,
                                            'shipping':shipping,'total_amount':total_amount})
@session_login_required
def save_to_cart(request):
    if request.method == "POST":
        quantity=request.POST.get('quantity')
        price=request.POST.get('price')
        totalprice=request.POST.get('totalprice')
        username=request.POST.get('username')
        productname=request.POST.get('productname')
        # Get all cart items for user and product
        existing_cart_items = cartDB.objects.filter(Username=username,ProductName=productname)
        if existing_cart_items.exists():
            #Merge Quantities If Duplicate Rows Found.
            cart_item=existing_cart_items.first() #Pick the first item
            total_quantity=cart_item.Quantity + quantity
            cart_item.Quantity = total_quantity
            cart_item.Total_Price = cart_item.Quantity * cart_item.Price
            cart_item.save()
            #Delete other duplicate entries if any
            if existing_cart_items.count() > 1 :
                existing_cart_items.exclude(id=cart_item.id).delete()
        else:
            # if not exists, add as new cart item
            product = productDB.objects.filter(Product_Name=productname).first()
            image = product.Product_Image if product else None

    cart=cartDB(Username=username,ProductName=productname,Quantity=quantity,Price=price,Total_Price=totalprice,ProductImage=image)
    cart.save()
    return redirect(cart_page)

@session_login_required
def update_cart_quantity(request,item_id):
    if request.method == "POST":
        qty = request.POST.get('action')
        try:
            cart_item = cartDB.objects.get(id=item_id)
            if qty == "increase":
                cart_item.Quantity += 1
            elif qty == "decrease":
                if cart_item.Quantity > 1 :
                    cart_item.Quantity -= 1
                else:
                    cart_item.delete()    #Remove from cart if quantity reaches 0
                    return redirect(cart_page)
            cart_item.Total_Price = cart_item.Quantity * cart_item.Price
            cart_item.save()
        except cartDB.DoesNotExist:
            pass
    return redirect(cart_page)

def delete_cart_item(request,item_id):
    data=cartDB.objects.filter(id=item_id)
    data.delete()
    return redirect(cart_page)
def checkout_page(request):
    cart_total = 0  # to store value
    username = request.session.get('Username')
    if username:
        cart_total = cartDB.objects.filter(Username=username).count()
    sub_total = 0
    shipping = 0
    total_amount = 0
    data = cartDB.objects.filter(Username=request.session['Username'])
    for i in data:
        sub_total += i.Total_Price
        if sub_total > 500:
            shipping = 50
        else:
            shipping = 100
        total_amount = sub_total + shipping
    return render(request,"Checkout_Page.html",{'cart_total':cart_total,'sub_total':sub_total,
                                            'shipping':shipping,'total_amount':total_amount})
def save_checkout_page(request):
    if request.method == "POST":
        customername=request.POST.get('name')
        customeremail=request.POST.get('email')
        customerplace=request.POST.get('place')
        customeraddress=request.POST.get('address')
        customerpincode=request.POST.get('pincode')
        customerphonenumber=request.POST.get('phone')
        total_amount=request.POST.get('totalamount')
        checkout=checkoutDB(Customer_Name=customername,
                            Customer_Email=customeremail,
                            Customer_Place=customerplace,
                            Customer_Address=customeraddress,
                            Customer_Pincode=customerpincode,
                            Customer_Phonenumber=customerphonenumber,
                            Total_Amount=total_amount)
        checkout.save()
        return redirect(payment_page)
def payment_page(request):
    cart_total = 0  # to store value
    username = request.session.get('Username')
    if username:
        cart_total = cartDB.objects.filter(Username=username).count()
    #Adding details for payment
    # Retrieve the data from checkoutDB with the specified ID
    customer=checkoutDB.objects.order_by('-id').first()
    #Get the amount of the specified customer
    pay=customer.Total_Amount
    amount=int(pay * 100)
    pay_str=str(amount)
    if request.method == "POST":
        order_currency = 'INR'
        client=razorpay.Client(auth=('rzp_test_0ib0jPwwZ7I1lT', 'VjHNO5zKeKxz8PYe7VnzwxMR'))
        payment = client.order.create({'amount':amount,'currency':order_currency})
    return render(request,"Payment_Page.html",{'cart_total':cart_total,'pay_str':pay_str})







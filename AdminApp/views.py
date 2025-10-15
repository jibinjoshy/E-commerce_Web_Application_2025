from django.shortcuts import render,redirect
from AdminApp.models import categoryDB,productDB
from django.core.files.storage import FileSystemStorage
from django.utils.datastructures import MultiValueDictKeyError
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from django.contrib import messages
from WebApp.models import contactDB

# Create your views here
def admin_dashboard_overview(request):
    category=categoryDB.objects.count()
    product=productDB.objects.count()
    return render(request,"Admin_Dashboard.html",{'category':category,'product':product})
def add_new_category(request):
    return render(request,"Add_New_Category.html")
def save_added_category(request):
    if request.method == "POST":
        category_name=request.POST.get('categoryname')
        category_description=request.POST.get('description')
        category_image=request.FILES['categoryimage']
        category=categoryDB(Category_Name=category_name,Category_Description=category_description,Category_Image=category_image)
        category.save()
        messages.success(request,"Category Saved Successfully.")
        return redirect(add_new_category)
def view_added_category(request):
    category=categoryDB.objects.all()
    return render(request,"View_Category.html",{'category':category})
def edit_added_category(request,categoryid):
    category=categoryDB.objects.get(id=categoryid)
    return render(request,"Edit_Added_Category.html",{'category':category})
def update_added_category(request,categoryid):
    if request.method == "POST":
        category_name=request.POST.get('categoryname')
        category_description=request.POST.get('description')
        try:
            category_image=request.FILES['categoryimage']
            fs=FileSystemStorage()
            file=fs.save(category_image.name,category_image)
        except MultiValueDictKeyError:
            file=categoryDB.objects.get(id=categoryid).Category_Image
        categoryDB.objects.filter(id=categoryid).update(Category_Name=category_name,Category_Description=category_description,Category_Image=file)
        messages.success(request, "Category Updated Successfully.")
        return redirect(view_added_category)
def delete_added_category(request,categoryid):
    category=categoryDB.objects.filter(id=categoryid)
    category.delete()
    messages.info(request, "Category Deleted")
    return redirect(view_added_category)

# =========================Product Details============================= #

def add_new_product(request):
    category=categoryDB.objects.all()
    return render(request,"Add_New_Product.html",{'category':category})
def save_new_product(request):
    if request.method == "POST":
        category_name=request.POST.get('categoryname')
        product_name=request.POST.get('productname')
        product_description=request.POST.get('description')
        product_price=request.POST.get('productprice')
        product_image=request.FILES['productimage']
        product=productDB(CategoryName=category_name,Product_Name=product_name,Product_Description=product_description,Product_Price=product_price,Product_Image=product_image)
        product.save()
        messages.success(request, "Product Saved Successfully.")
        return redirect(add_new_product)
def view_added_product(request):
    product=productDB.objects.all()
    return render(request,"View_Products.html",{'product':product})
def edit_added_product(request,productid):
    category=categoryDB.objects.all()
    product=productDB.objects.get(id=productid)
    return render(request,"Edit_Added_Products.html",{'product':product,'category':category})
def update_added_products(request,productid):
    if request.method == "POST":
        category_name=request.POST.get('categoryname')
        product_name=request.POST.get('productname')
        product_description=request.POST.get('description')
        product_price=request.POST.get('productprice')
        try:
            product_image=request.FILES['productimage']
            fs=FileSystemStorage()
            file=fs.save(product_image.name,product_image)
        except MultiValueDictKeyError:
            file=productDB.objects.get(id=productid).Product_Image
        productDB.objects.filter(id=productid).update(CategoryName=category_name,Product_Name=product_name,Product_Description=product_description,Product_Price=product_price,Product_Image=file)
        messages.success(request, "Product Updated Successfully.")
        return redirect(view_added_product)
def delete_added_products(request,productid):
        product=productDB.objects.filter(id=productid)
        product.delete()
        messages.info(request, "Product Deleted")
        return redirect(view_added_product)

def admin_login_page(request):
    return render(request,"Admin_Login_Page.html")
def admin_login(request):
    if request.method == "POST":
        uname=request.POST.get('username')
        pswd=request.POST.get('password')
        if User.objects.filter(username__contains=uname).exists():
            x=authenticate(username=uname,password=pswd)
            if x is not None:
                login(request,x)
                request.session['username']=uname
                request.session['password']=pswd
                messages.success(request, "Welcome To Infinity7 Admin Dashboard.")
                return redirect(admin_dashboard_overview)
            else:
                messages.error(request, "Invalid Username/Password.")
                return redirect(admin_login_page)
        else:
            messages.error(request, "User Not Found.")
            return redirect(admin_login_page)

def admin_logout(request):
    del request.session['username']
    del request.session['password']
    return redirect(admin_login_page)
def user_message_page(request):
    data=contactDB.objects.all()
    return render(request,"User_Message_Page.html",{'data':data})
def delete_user_message(request,user_id):
    data=contactDB.objects.filter(id=user_id)
    data.delete()
    return redirect(user_message_page)






import random

from django.contrib.auth import authenticate, login
from django.contrib.auth.hashers import check_password
from django.contrib.auth.models import Group
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse, request
from django.shortcuts import render, redirect
from .models import *


# Create your views here.

def loginn(request):
    return render(request, 'loginn.html')


def login_post(request):
    uname = request.POST['textfield']
    passw = request.POST['textfield2']
    data = authenticate(username=uname, password=passw)
    if data:
        login(request, data)
        if data.is_superuser:
            return redirect('/homepage')
        if data.groups.filter(name = "shop").exists():
            request.session['sid'] = User.objects.get(id = request.user.id).id
            return redirect('/shopshop_home')

        return HttpResponse("<script>alert('User not found');window.location='/';</script>")
    return HttpResponse("<script>alert('Invalid User');window.location='/';</script>")


def forgot_email(request):
    return render(request, "forgot_email.html")


def forgot_email_post(request):
    email = request.POST['textfield']
    data = User.objects.filter(username=email)
    if data.exists():
        request.session['fid'] = data[0].id
        otp = str(random.randint(0000, 9999))
        print(otp)
        request.session['otp'] = otp
        return redirect('/forgot_otp')
    return HttpResponse("<script>alert('invalid email');window.location='/';</script>")


def forgot_otp(request):
    return render(request, "forgot_otp.html")


def forgot_otp_post(request):
    uotp = request.POST['textfield']
    if uotp == request.session['otp']:
        return redirect('/forgot_change')
    return HttpResponse("<script>alert('otp invalid');window.location='/';</script>")


def forgot_change(request):
    return render(request, "forgot_change.html")


def forgot_change_post(request):
    npass = request.POST['textfield']
    cpass = request.POST['textfield2']
    if npass == cpass:
        obj = User.objects.get(id=request.session['fid'])
        obj.set_password(npass)
        obj.save()
        return HttpResponse("<script>alert('Password updated');window.location='/';</script>")
    return HttpResponse("<script>alert('Password Incorrect');window.location='/';</script>")


########################################### ADMIN MODULE ####################################################


def homepage(request):
    return render(request, "admin/Admin_homepage.html")


def change_passw_Admin(request):
    return render(request, 'admin/change_passw_admin.html')


def change_passw_Admin_post(request):
    cpass = request.POST['textfield']
    npass = request.POST['textfield2']
    confirm = request.POST['textfield3']
    data = check_password(cpass, request.user.password)
    if data:
        if npass == confirm:
            obj = request.user
            obj.set_password(npass)
            obj.save()
            return HttpResponse("<script>alert('Password updated');window.location='/';</script>")
        return HttpResponse("<script>alert('Password Incorrect');window.location='/';</script>")
    return HttpResponse("<script>alert('Password Invalid');window.location='/';</script>")


def addfuelprice(request):
    return render(request, "admin/add fuel price.html")


def addfuelprice_post(request):
    type = request.POST['type']
    price = request.POST['textfield']
    date = request.POST['textfield2']
    obj = Fuel_price()
    obj = Fuel_price()
    obj.price = price
    obj.type = type
    obj.date = date
    obj.save()
    return HttpResponse("<script>alert('Fuel price added Successfully');window.location='/';</script>")


def viewfuelprice(request):
    data = Fuel_price.objects.all()
    return render(request, "admin/view fuel price.html", {'data': data})


# def edit_fuelprice(request):
#     return render(request,'admin/edit_fuel_price.html')
#
# def edit_fuelprice_post(request):
#     return HttpResponse("<script>alert('Fuel price updated Successfully');window.location='/';</script>")


def remove_fuelprice(request, id):
    Fuel_price.objects.get(id=id).delete()
    return HttpResponse("<script>alert('Fuel price removed');window.location='/';</script>")


def addproduct(request):
    return render(request, "admin/add product.html")


def addproduct_post(request):
    name = request.POST['textfield']
    photo = request.FILES['textfield2']
    fs = FileSystemStorage()
    photo = fs.save(photo.name, photo)

    obj = product()
    obj.name = name
    obj.photo = fs.url(photo)
    obj.save()
    return HttpResponse("<script>alert('Product added successfully');window.location='/addproduct';</script>")


def viewproduct(request):
    data = product.objects.all()
    return render(request, "admin/view product.html", {'data': data})


#
# def edit_product(request):
#     return render(request,'admin/edit_product.html')
#
# def edit_product_post(request):
#     return HttpResponse("<script>alert('product updated Successfully');window.location='/';</script>")

def remove_product(request, id):
    product.objects.get(id=id).delete()
    return HttpResponse("<script>alert('product  removed Successfully');window.location='/';</script>")


def viewverifyshopfuelproviderhospitalmechanical(request):
    data = Hospital_mechanic_fuel_shop.objects.all()
    return render(request, "admin/view & verify shop_fuel provider_hospital_mechanical .html", {'data': data})


def viewfeedback(request):
    data = Feedback.objects.all()
    return render(request, "admin/view feedback.html", {'data': data})


def viewreview(request):
    data = product_review.objects.all()
    return render(request, "admin/VIEW REVIEW.html", {'data': data})


def viewverifiedshopfuelproviderhospitalmechanical(request):
    data = Hospital_mechanic_fuel_shop.objects.all()
    return render(request, "admin/view verified shop_hospital_mechanic_fuel provider.html", {'data': data})


def viewuser(request):
    data = users.objects.all()
    return render(request, "admin/viewuser.html", {'data': data})


################################################  SHOP MODULE  ##########################################################




def shopshop_home(request):
    return render(request,"Shop/shop_home.html")

def shopaddproduct(request):
    return render(request, "Shop/Add product.html")

def shopaddproduct_post(request):
    prod = request.POST['prod']
    image = request.FILES['fileField']
    fs = FileSystemStorage()
    image = fs.save(image.name,image)
    price = request.POST['textfield']
    quantity = request.POST['textfield']

    obj = Product_Stock()
    obj.PRODUCT_id = prod
    obj.SHOP_id = request.session['sid']
    obj.image = fs.url(image)
    obj.price = price
    obj.qty = quantity
    obj.save()
    return HttpResponse("<script>alert('Product added successfully');window.location='/shopshop_home';</script>")


def shopchange_password(request):
    return render(request,"Shop/change_password.html")

def shopchange_password_post(request):
    return HttpResponse("<script>alert('Password changed successfully');window.location='';</script>")


def shopregister(request):
    return render(request,"Shop/register.html")

def shopregister_post(request):
    Name = request.POST['textfield']
    Email = request.POST['textfield2']
    Phone = request.POST['textfield3']
    type = request.POST['RadioGroup1']
    Location1 = request.POST['textfield4']
    Location2 = request.POST['textfield5']
    Proof = request.FILES['textfield6']
    fs = FileSystemStorage()
    Proof = fs.save(Proof.name, Proof)
    Password = request.POST['textfield7']
    ConfirmPassword = request.POST['textfield8']
    obj1 = User()
    obj1.username = Email
    obj1.password = Password
    obj1.save()

    obj1.groups.add(Group.objects.get(name=type))

    obj = Hospital_mechanic_fuel_shop()
    obj.LOGIN_id = obj1.id
    obj.name = Name
    obj.email =  Email
    obj.phone = Phone
    obj.proof = fs.url(Proof)
    obj.status = 'pending'
    obj.type = type
    obj.lattitude = Location1
    obj.longitude= Location2
    obj.save()


    return HttpResponse("<script>alert('Password changed successfully');window.location='/';</script>")


def shopupdate_product(request):
    return render(request,"Shop/update_product.html")

def shopupdate_product_post(request):
    return HttpResponse("<script>alert('Password changed successfully');window.location='';</script>")



def shopshopview_Products(request):
    data = Product_Stock.objects.all()
    return render(request,"Shop/shopview_Products.html",{'data':data})



def shopviewproducts(request):
    data=Product_Stock.objects.all()
    return render(request,"Shop/view products.html",{'data':data})


def shoporder_history(request):
    return render(request,"Shop/order_history.html")

def shoporder_history_post(request):
    return HttpResponse("<script>alert('Password changed successfully');window.location='';</script>")



def shopview_review(request):
    data=product_review.objects.all()
    return render(request,"Shop/view_review.html",{'data':data})


def shopviewordersandorderedproducts(request):
    data = Order.objects.all()
    return render(request,"Shop/vieworders and ordered products.html",{'data':data})
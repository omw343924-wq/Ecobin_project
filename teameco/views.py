from django.shortcuts import render,HttpResponse,redirect
from teameco.models import *
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from  django.contrib.auth.models import User
from django.db.models import Sum
from .models import adminsignin

# Create your views here.

def home(request):
    return render(request,"home.html")

def demo1(request):
    return render(request,"AboutUs.html")

def demo2(request):
    return render(request,"awareness3.html")

def demo3(request):
    return render(request,"news.html")

def demo4(request):
     if request.method == "POST":
          name=request.POST['name']
          email=request.POST['email']
          number=request.POST['number']
          subject=request.POST['subject']
          msg=request.POST['msg']
          data=contactus.objects.create(name=name,email=email,number=number,subject=subject,msg=msg)
          data.save()
          return redirect('home')
     else:
        return render(request,"Contactus.html")

def demo5(request):

    if request.method == "POST":

        email = request.POST.get('email')
        password = request.POST.get('password')
        role = request.POST.get('role')


        # -------------------------------
        # CHECK EMPTY FIELDS
        # -------------------------------

        if not email or not password or not role:

            messages.error(
                request,
                "Please enter Email, Password and Marketplace."
            )

            return redirect('loginpage')


        # -------------------------------
        # CHECK MARKETPLACE
        # -------------------------------

        if role not in ["Seller", "Buyer"]:

            messages.error(
                request,
                "Please select a valid Marketplace."
            )

            return redirect('loginpage')


       
        users = User.objects.filter(
            email=email
        )


        if not users.exists():

            messages.error(
                request,
                "Email is not registered."
            )

            return redirect('loginpage')


      

        authenticated_user = None

        for user_obj in users:

            user = authenticate(
                request,
                username=user_obj.username,
                password=password
            )

            if user is not None:

                authenticated_user = user
                break



        if authenticated_user is None:

            messages.error(
                request,
                "Invalid email or password."
            )

            return redirect('loginpage')


       
        try:

            data = adminsignin.objects.get(
                email=email,
                role=role
            )

        except adminsignin.DoesNotExist:

            messages.error(
                request,
                "Marketplace does not match your account."
            )

            return redirect('loginpage')




        login(
            request,
            authenticated_user
        )


    

        request.session['fullname'] = data.fullname
        request.session['email'] = data.email
        request.session['address'] = data.address
        request.session['role'] = data.role



        if data.role == "Seller":

            return redirect('userdash')



        elif data.role == "Buyer":

            return redirect('buyerdash')


        messages.error(
            request,
            "Invalid Marketplace."
        )

        return redirect('loginpage')


    return render(
        request,
        "Loginpage.html"
    )

def demo6(request):

    if request.method == "POST":

        fullname = request.POST['fullname']
        email = request.POST['email']
        password = request.POST['password']

        # Validate password strength using Django's password validators
        try:
            validate_password(password)
        except ValidationError as e:
            messages.error(request, ", ".join(e.messages))
            return redirect('signin')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email Already Registered!!")
            return redirect('signin')

       
        user = User.objects.create_user(
            username=email,
            email=email,
            password=password
        )

     
        address = request.POST['address']
        city = request.POST['city']
        state = request.POST['state']
        role = request.POST['role']

   
        data = adminsignin.objects.create(
            fullname=fullname,
            email=email,
            password=password,
            address=address,
            city=city,
            state=state,
            role=role
        )

        data.save()

       
        request.session['fullname'] = data.fullname
        request.session['email'] = data.email
        request.session['address'] = data.address
        request.session['role'] = data.role

    
        if role == "Seller":
            return redirect('userdash')

        elif role == "Buyer":
            return redirect('buyerdash')

        else:
            return render(request, "SignIn.html", {
                "error": "Please select Marketplace"
            })

    return render(request, "SignIn.html")

def demo7(request):
    return render(request,'navbar.html')

def demo8(request):

    totalweight = myinventory.objects.aggregate(
        totalweight=Sum('weight')
    )['totalweight'] or 0

    totalcenter = collectoraddress.objects.all().count()

    role=request.session.get('role')
    if role!= "Seller":
        return redirect('signin')
    fullname=request.session.get('fullname')
    email = request.session.get('email')
    address=request.session.get('address')
    data = adminsignin.objects.get(fullname=fullname,email=email,address=address,role=role)

    return render(request, "userdash.html", {
        'totalweight': totalweight,
        'totalcenter': totalcenter,
        'data': data
    })


def demo9(request):
    return render(request,"navbar2.html")

def demo10(request):
        if request.method == "POST":
                centername=request.POST['centername']
                category=request.POST['category']
                quantity=request.POST['quantity']
                weight=request.POST['weight']
                condition=request.POST['condition']
                description=request.POST['description']
                data=myinventory.objects.create(centername=centername,category=category,quantity=quantity,weight=weight,condition=condition,description=description)
                data.save()
                return redirect('addinventory')
        else:
               return render(request,"myinventory.html") 
        

def demo11(request):
    data = myinventory.objects.all()

    totalitem = myinventory.objects.aggregate(totalitem=Sum('quantity'))['totalitem'] or 0

    totalweight = myinventory.objects.aggregate(totalweight=Sum('weight'))['totalweight'] or 0

    return render(request, "myewaste.html", {'data': data,'totalitem': totalitem,'totalweight': totalweight})

def demo12(request):
            if request.method == "POST":
                    centername=request.POST['centername']
                    address=request.POST['address']
                    wastetype=request.POST['wastetype']
                    weight=request.POST['weight']
                    number=request.POST['number']         
                    data=choosecenter.objects.create(centername=centername,address=address,wastetype=wastetype,weight=weight,number=number)
                    data.save()
                    return redirect('sheduled')
            else:
                    return render(request,"Sheduledpickup.html")

def demo13(request):
    data=collectoraddress.objects.all()
    return render(request,"Recyclingcenters.html",context={'data':data})
                

def demo14(request):
    data = adminsignin.objects.filter(role="Seller")
    data = adminsignin.objects.filter(role="Buyer")
    data = adminsignin.objects.all()
    totalusers=adminsignin.objects.all().count()
    totalcenters=choosecenter.objects.all().count()
    totalrecyclingcenters=collectoraddress.objects.all().count()
    return render(request,"AdminDash.html",context={'data':data , 'totalusers':totalusers , 'totalcenters':totalcenters , 'totalrecyclingcenters':totalrecyclingcenters})
            
    

def demo15(request):
    return render(request,"Navbar3.html")

def demo16(request):
    data = adminsignin.objects.filter(role="Seller")
    data = adminsignin.objects.filter(role="Buyer")
    data = adminsignin.objects.all()
    return render(request,"AdminSeller.html",context={'data':data})
        

def demo17(request):
    return render(request,"CollectorAdmin.html")

def demo18(request):
    return render(request,"navbar4.html")

def demo19(request):
    totalcen = choosecenter.objects.all().count()
    role=request.session.get('role')
    if role!= "Buyer":
         return redirect('signin')
    fullname=request.session.get('fullname')
    email = request.session.get('email')
    address=request.session.get('address')
   
    
    data = adminsignin.objects.get(fullname=fullname,email=email,address=address,role=role)
    
    return render(
        request,"BuyerDash.html",context={'totalcen': totalcen,'data': data})

def demo20(request):
    if request.method == "POST":
            shopname=request.POST['shopname']
            ownername=request.POST['ownername']
            number=request.POST['number']
            address=request.POST['address']
            openingtime=request.POST['openingtime']  
            closeingtime=request.POST['closeingtime']   
            services=request.POST['services']    
            description=request.POST['description']
            data=collectoraddress.objects.create(shopname=shopname,ownername=ownername,number=number,address=address,openingtime=openingtime,closeingtime=closeingtime,services=services,description=description)
            data.save()
            return redirect('collectoraddress')
    else:
            return render(request,"collectoraddress.html")

def demo21(request):
    data=choosecenter.objects.all()
    return render(request,"choosecentre.html",context={'data':data})
            
   
def demo22(request):
    data=choosecenter.objects.all()
    return render(request,"mypickups.html",context={'data':data})

def demo23(request):
    return render(request,"homefooter.html")

def demo24(request):
    return render(request,"contactfooter.html")

def demo25(request):
    return render(request,"buyerfooter.html")

def demo26(request):
    return render(request,"pickupfooter.html")

def demo27(request):
    return render(request,"userfooter.html")

def demo28(request):
    return render(request,"sheduledfooter.html")

def demo29(request):
    return render(request,"recyclefooter.html")

def demo30(request):
    return render(request,"EditProfile.html")

def demo31(request):
    return render(request,"editbuyer.html")

def demo32(request):
    data=adminsignin.objects.last()
    return render(request,"editadmin.html",{'data':data})

def updateadmin(request,id):
    print(id)
    data=adminsignin.objects.get(id=id)
    if request.method == 'POST':
            email=request.POST['email']
            password=request.POST['password']
            role=request.POST['role']
            data.email=email
            data.password=password
            data.role=role
            data.save()
            return redirect('admindash')
    else:
        return render(request,'updateadmin.html',context={'data':data})

def demo33(request):
    data=contactus.objects.all()
    return render(request,"feedback.html",context={'data':data})
   

def deleteaccount(request,id):
    print(id)
    data=adminsignin.objects.get(id=id)
    data.delete()
    return redirect('admindash')


def logoutpage(request):
    logout(request)
    return redirect('home')

def deleterecord(request,id):
    print(id)
    data=contactus.objects.get(id=id)
    data.delete()
    return redirect('feedback')

def delete(request,id):
    print(id)
    data=myinventory.objects.get(id=id)
    data.delete()
    return redirect('myewaste')


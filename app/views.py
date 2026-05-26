from django.shortcuts import render
from.models import *

# Create your views here.
def  registerpage(request):
    return render(request,'app/register.html')

# view for user registration

def Userregister(request):
    if request.method=='POST':
        fname=request.POST['fname']
        lname=request.POST['lname'] 
        email=request.POST['email']
        contact=request.POST['contact']
        password=request.POST['password']
        cpassword=request.POST['cpassword']
    # first we will validate the user already exist 
    user=User.objects.filter(Email=email)
    if user:
        message="User already exist"
        return render(request,"app/register.html",{'msg':message})
    else:
        if password==cpassword:
            newuser=User.objects.create(Firstname=fname,Lastname=lname,Email=email,Contact=contact,Password=password)
            message="User register Successfully"
            return render(request,"app/login.html",{'msg':message})
        else:
            message="Password and Conform Password Doesnot Match"
            return render(request,"app/register.html",{'msg':message})
        


# Login views
def LoginPage(request):
    return render(request,"app/login.html")


# Login User
def LoginUser(request):
    if request.method=="POST":
        email=request.POST['email']
        password=request.POST['password']

        # Checking the email id with database
        user=User.objects.get(Email=email)

        if user:
            if user.Password==password:
                # we are getting user data in session
                request.session['Firstname']=user.Firstname
                request.session['Lastname']=user.Lastname
                request.session['Email']=user.Email
                return render(request,"app/home.html")
            else:
                message="Password Does not match"
                return render(request,"app/login.html",{'msg':message})

        else:
            message="User Does not exist"
            return render(request,"app/register.html",{'msg':message})
    


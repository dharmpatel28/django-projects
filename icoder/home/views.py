from django.shortcuts import render, HttpResponse,redirect
from .models import Contact
from django.contrib import messages
from blog.models import Post
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout 
from datetime import date
from django.conf import settings
# from django.contrib.auth.decorators import login_required

# Create your views here.

def home(request):
    return render(request, 'home/home.html')

def about(request):
    if request.user.is_authenticated:  # to stop user accessing website without login or register 
        return render(request, 'home/about.html')
    else:
        return redirect(f"{settings.LOGIN_URL}?next={request.path}")

def contact(request):
    if request.user.is_authenticated:
        contacted = False
        if request.method == "POST":
            name = request.POST.get("name", "")
            email = request.POST.get("email", "")
            phone = request.POST.get("phone", "")
            content = request.POST.get("floatingTextarea", "")

            # contacted = True

            if len(name)==0 or len(email)==0 or len(phone)==0 or len(content)==0:
                messages.error(request, "Please fill the form correctly.")
            else:
                contact = Contact(name=name,email=email, phone=phone, content=content)
                contact.save()  
                messages.success(request, "your message has been successfully sent.") 
            
        return render(request, 'home/contact.html', {'contacted': contacted})

    else:
        return redirect(f"{settings.LOGIN_URL}?next={request.path}")

def search(request):
    if request.user.is_authenticated:
        query = request.GET['query'].lower()

        if len(query)>80:
            allposts=Post.objects.none()

        else:
            allposts= Post.objects.filter(title__icontains=query) | Post.objects.filter(content__icontains=query) | Post.objects.filter(slug__icontains=query) | Post.objects.filter(author__icontains=query)
            context= {'allposts':allposts, 'query': query}
        
        return render(request, 'home/search.html', context)   

    else:
        return redirect(f"{settings.LOGIN_URL}?next={request.path}")

def handlesignup(request):
    if request.method=='POST':
        username=request.POST['username']
        fname= request.POST['fname']
        lname= request.POST['lname']
        email=request.POST['email']
        pass1=request.POST['pass1']
        pass2=request.POST['pass2']
        contact=request.POST['contact']
        dob=request.POST['dob']
        gender=request.POST['gender']

        #check errorneous inputs
        if len(username) < 5 or len(username) > 15:
            messages.error(request, "Invalid Username, username should be between 5 to 15 Characters.")
            return redirect('home')
        
        if  not username.isalnum():
            messages.error(request, "Invalid Username, username contains only alpahabet and numbers.")
            return redirect('home')
        
        if pass1 != pass2:
            messages.error(request, "Invalid password, password should be same.")
            return redirect('home')
        
        if dob is not None:
            today = date.today() 
            year = int(today.year)
            dob = int(dob.split('-')[0])
            age = year-dob

            if age <= 16:
                messages.error(request, "User must be atleast 16 years old")
                return redirect('home') 
                  

        # create the user
        myuser = User.objects.create_user(username,email,pass1)
        myuser.first_name = fname
        myuser.last_name = lname
        myuser.contact = contact
        myuser.dob = dob
        myuser.gender = gender
        myuser.save()
        messages.success(request,'Your account has been created successfully')
        return redirect('home')

    else:
        return HttpResponse('404 - nOT fOUND')  

def handlelogin(request):

    if request.method=='POST':
        loginusername=request.POST['loginusername']
        loginpassword=request.POST['loginpassword']

        user = authenticate(username=loginusername,password=loginpassword)

        if user is not None:
            login(request,user)
            messages.success(request, 'Welcome '+ str(user.last_name))
            return redirect('bloghome')
        else:
            messages.error(request, 'Invalid Credentials, please try again !!')
            return redirect('home')

    return HttpResponse('404-not-found')

def handlelogout(request):
    logout(request)
    # messages.success(request, 'Successfully logged out')
    return redirect('home')   

 
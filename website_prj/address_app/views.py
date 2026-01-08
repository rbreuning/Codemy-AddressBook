from django.shortcuts import render, get_object_or_404, redirect
from .models import Contact
from django.contrib import messages
from .forms import UpdateContact, SignUpForm, UpdateUserForm, ChangePasswordForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User

def home(request):
	var_contacts = Contact.objects.all()
	return render(request,'home.html',{"dsp_contacts":var_contacts})

def aboutx(request):
	return render(request,'aboutzz.html',{})	

def update_user(request):
	if request.user.is_authenticated:
		current_user = User.objects.get(id=request.user.id)
		user_form = UpdateUserForm(request.POST or None,instance=current_user)
		if user_form.is_valid():
			user_form.save()

			login(request,current_user)
			messages.success(request,"User Info has been updated")
			return redirect('home')

		return render(request,'update_user.html',{'user_form':user_form})
	else:
		messages.success(request,"Must be logged in to update Info")
		return redirect('login')
# Update

def update_password(request):
	if request.user.is_authenticated:
		current_user = request.user

		form = ChangePasswordForm(current_user,request.POST)
	
	return render(request,'update_password.html',{"form":form})


def login_user(request):
	if request.method == "POST":
		username = request.POST['username']
		password = request.POST['password']		
		user = authenticate(request,username=username,password=password)
		if user is not None: 
			login(request,user)
			messages.success(request,"Login Successful")
			return redirect('home')
		else:
			messages.success(request,"Login Failed, Try Again....")
			return redirect('login')
		
	else:
		return render(request,'login.html',{})	

# then we can reference the username from the tuple in another page to demo#  
#{%if username%}
#  hello({{username}})
#{%endif%}

	

def logout_user(request):
	logout(request)	
	messages.success(request,"User has been logged out")
	return redirect('home')

def register_user(request):
	form = SignUpForm()
	if request.method == 'POST':
		form = SignUpForm(request.POST)

		if form.is_valid:
			form.save()
			#then do the login
			username = form.cleaned_data['username']
			password = form.cleaned_data['password1']
			user = authenticate(username=username,password=password)
			login(request,user)
			messages.success(request,"User has been created")
			return redirect('home')
		else:
			messages.success(request,"Looks like there was an error, try again")
			return redirect('register')
	else:
		return render(request,'register.html',{'form':form})	


def contact(request,pk):
	contact_var2 = get_object_or_404(Contact, id=pk)
	form = UpdateContact(request.POST or None,request.FILES or None,instance=contact_var2)
	if form.is_valid():

		form.save()
		messages.success(request,"Contact has been updated")
		return redirect('home')
	else:	
		return render(request,'contact.html',{"dsp2_contact":contact_var2, "form":form})	

	return render(request,'contact.html',{"dsp2_contact":contact_var2, "form":form})	
	
def delete_contact(request, pk):
	contact = get_object_or_404(Contact, id=pk)
	names = f"{contact.first_name} {contact.last_name}"
	contact.delete()
	messages.success(request,f"{names} has been deleted")
	return redirect('home')	

def add(request):
	form = UpdateContact(request.POST or None,request.FILES or None)
	if form.is_valid():

		form.save()
		messages.success(request,"Contact has been Added")
		return redirect('home')
	else:	
		return render(request,'add.html',{"form":form})	

	return render(request,'contact.html',{"form":form})	

	return render(request,'add.html',{})	


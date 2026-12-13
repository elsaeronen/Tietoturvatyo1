from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render

###fix for flaw 3:
#import logging
#from django.contrib.auth.signals import user_login_failed
#from django.dispatch import receiver


#security_logger = logging.getLogger("security")

#@receiver(user_login_failed)
#def log_failed_login(sender, credentials, request, **kwargs):
#    ip = request.META.get("REMOTE_ADDR") if request else "unknown"
#    security_logger.warning("Failed login: username=%s ip=%s", credentials.get("username"), ip)
##

def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/login/")
    else:
        form = UserCreationForm()
    return render(request, "signup.html", {"form": form})
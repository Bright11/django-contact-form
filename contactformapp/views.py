from django.shortcuts import render,redirect
from .forms import ContactForm
from django.utils.html import strip_tags
from django.core.mail import EmailMessage
from django.contrib import messages
from django.template.loader import render_to_string

# Create your views here.

def contactform(request):
    form=ContactForm(request.POST or None)
    if form.is_valid():
        name=form.cleaned_data['name']
        email=form.cleaned_data['email']
        subject=form.cleaned_data['subject']
        message=form.cleaned_data['message']
        html_message= render_to_string('pages/email_template.html',{
            'name':name,
            'email':email,
            'subject':subject,
            'message':message
        })
        plain_message=strip_tags(html_message)
        try:
            email_message=EmailMessage(
                subject=subject,
                body=html_message,
                from_email=email,
                to=['brightsafo2025@gmail.com']
            )
            email_message.content_subtype='html'
            email_message.send()
            messages.success(request,"Thank you for your message")
        except Exception as e:
            messages.error(request,"Something went wrong")
            return redirect(request.META.get('HTTP_REFERER','/'))
    return render(request,'pages/contactform.html',{'form':form})
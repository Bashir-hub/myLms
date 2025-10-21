from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import ContactMessage
from django.core.mail import send_mail

def contact_form(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        # Save to the database
        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        messages.success(request, 'Your message has been sent successfully!')
        return redirect('contact_form')  # Redirect back to the same page

    return render(request, 'contact/contact_form.html')


@staff_member_required
def view_contact_messages(request):
    messages_list = ContactMessage.objects.all().order_by('-sent_at')
    return render(request, 'contact/view_messages.html', {'messages_list': messages_list})

@staff_member_required
def delete_message(request, message_id):
    message_obj = get_object_or_404(ContactMessage, id=message_id)
    message_obj.delete()
    messages.success(request, "Message deleted successfully.")
    return redirect('view_contact_messages')



@staff_member_required
def reply_message(request, message_id):
    message_obj = get_object_or_404(ContactMessage, id=message_id)

    if request.method == 'POST':
        subject = request.POST.get('subject')
        reply_message = request.POST.get('reply_message')

        send_mail(
            subject=subject,
            message=reply_message,
            from_email='bashiribrahimsani6@gmail.com',  # Match EMAIL_HOST_USER
            recipient_list=[message_obj.email],
            fail_silently=False,
        )

          # ✅ Mark as replied
        message_obj.is_replied = True
        message_obj.save(update_fields=['is_replied'])

        messages.success(request, f"Reply sent to {message_obj.email}")
        return redirect('view_contact_messages')

    return render(request, 'contact/reply_message.html', {'message_obj': message_obj})


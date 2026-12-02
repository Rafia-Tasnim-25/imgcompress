from django.shortcuts import redirect, render
from .forms import PhotoUploadForm
from .models import Photo


def upload_photo(request):
    if request.method == "POST":
        form = PhotoUploadForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("upload_photo")
    else:
        form = PhotoUploadForm()

    photos = Photo.objects.order_by("-uploaded_at")
    return render(request, "gallery/upload.html", {"form": form, "photos": photos})



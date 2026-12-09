import uuid
from django.http import FileResponse
from django.shortcuts import render
from django.utils.text import slugify

from .forms import ImageCompressForm
from .utils import compress_image


def upload_and_compress(request):
    if request.method == "POST":
        form = ImageCompressForm(request.POST, request.FILES)
        if form.is_valid():
            title = form.cleaned_data.get("title", "")
            uploaded_file = form.cleaned_data["image"]

            title_slug = slugify(title) or "photo"
            unique_number = uuid.uuid4().int % 10**8
            renamed = f"{title_slug}-{unique_number}"

            # Compresses into an in-memory BytesIO buffer (not saved to MEDIA_ROOT)
            buffer = compress_image(
                uploaded_file,
                filename=renamed,
                output_format="WEBP",
            )
            buffer.seek(0)

            download_name = getattr(buffer, "name", f"{renamed}.webp")
            return FileResponse(
                buffer,
                as_attachment=True,
                filename=download_name,
                content_type="image/webp",
            )
    else:
        form = ImageCompressForm()

    return render(request, "gallery/upload.html", {"form": form})
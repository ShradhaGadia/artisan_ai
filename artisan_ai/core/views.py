from django.shortcuts import render
from .utils import (
    generate_product_description, 
    generate_upscale_description,
    generate_color_palette,
)

def home(request):
    return render(request, 'home.html')

def generate_description(request):
    list_desc = []
    upscale_desc = []
    palette = []

    if request.method == 'POST':
        # reuse previous session if available
        if 'last_desc' in request.session and 'last_upscale' in request.session:
            list_desc = request.session['last_desc']
            upscale_desc = request.session['last_upscale']
            palette = request.session.get('last_palette', [])
        else:
            name = request.POST.get("product_name")
            price = request.POST.get("price")
            tone = request.POST.get("tone", "").strip()
            audience = request.POST.get("audience", "").strip()

            list_desc = generate_product_description(name, tone)
            upscale_desc = generate_upscale_description(name, price, audience)
            palette = generate_color_palette(name, tone)

            # store in session
            request.session['last_desc'] = list_desc
            request.session['last_upscale'] = upscale_desc
            request.session['last_palette'] = palette

    else:
        # clear session on GET
        request.session.pop('last_desc', None)
        request.session.pop('last_upscale', None)
        request.session.pop('last_palette', None)

    return render(request, "descriptions.html", {
        "desc": list_desc,
        "upscale": upscale_desc,
        "palette": palette,
    })

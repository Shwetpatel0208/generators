from django.shortcuts import render
from .simple_generator import generate_text

def index(request):

    output = ""

    if request.method == "POST":

        seed = request.POST.get("seed")

        output = generate_text(seed)

    return render(request, "index.html", {"output": output})

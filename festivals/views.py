from django.db.models import Q
from django.shortcuts import get_object_or_404, render
from .models import Festival

def festival_list(request):
    festivals = Festival.objects.all()
    query = request.GET.get("q", "").strip()
    region = request.GET.get("region", "").strip()
    category = request.GET.get("category", "").strip()
    if query:
        festivals = festivals.filter(Q(name__icontains=query) | Q(country__icontains=query) | Q(summary__icontains=query))
    if region:
        festivals = festivals.filter(region=region)
    if category:
        festivals = festivals.filter(category=category)
    context = {
        "festivals": festivals,
        "query": query,
        "selected_region": region,
        "selected_category": category,
        "regions": Festival.objects.order_by().values_list("region", flat=True).distinct(),
        "categories": Festival.objects.order_by().values_list("category", flat=True).distinct(),
        "total_count": Festival.objects.count(),
    }
    return render(request, "festivals/index.html", context)

def festival_detail(request, slug):
    festival = get_object_or_404(Festival, slug=slug)
    return render(request, "festivals/detail.html", {"festival": festival})

from datetime import datetime
from typing import Optional
from django.shortcuts import get_object_or_404, render
from django.db.models import Q
from .models import Item, Category


def _parse_date(date_str: Optional[str]) -> Optional[datetime]:
    if not date_str:
        return None
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%Y.%m.%d"):
        try:
            return datetime.strptime(date_str, fmt)
        except ValueError:
            continue
    return None


def index(request):
    """Public listing with search by title, publish date, and category."""
    items = Item.objects.filter(is_published=True)

    query = request.GET.get("q", "").strip()
    date_str = request.GET.get("date", "").strip()
    category_slug = request.GET.get("category", "").strip()

    if query:
        items = items.filter(title__icontains=query)

    if date_str:
        dt = _parse_date(date_str)
        if dt is not None:
            items = items.filter(published_at__date=dt.date())

    if category_slug:
        items = items.filter(category__slug=category_slug)

    items = items.select_related("category").order_by("-published_at", "-created_at")
    categories = Category.objects.order_by("name")

    context = {
        "items": items,
        "categories": categories,
        "q": query,
        "date": date_str,
        "category_slug": category_slug,
    }
    return render(request, "cmsapp/index.html", context)


def item_detail(request, slug: str):
    item = get_object_or_404(
        Item.objects.select_related("category"), slug=slug, is_published=True
    )
    return render(request, "cmsapp/item_detail.html", {"item": item})


def category_items(request, slug: str):
    category = get_object_or_404(Category, slug=slug)
    items = (
        Item.objects.filter(is_published=True, category=category)
        .select_related("category")
        .order_by("-published_at", "-created_at")
    )
    return render(request, "cmsapp/category_items.html", {"category": category, "items": items})

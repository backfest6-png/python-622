from django.core.paginator import Paginator
from django.http import Http404
from django.shortcuts import render

from .data import CATEGORIES, POSTS


def index(request):
    context = {
        "blog_name": "Заметки Екатерины",
        "description": "Блог об обучении программированию и новых проектах.",
        "author": {
            "name": "Екатерина",
            "role": "Автор блога",
        },
        "tags": ["Python", "Django", "SQLite"],
    }
    return render(request, "blog/index.html", context)


def about(request):
    context = {
        "project_title": "О проекте",
        "author_name": "Екатерина",
        "project": {
            "purpose": "Учебный блог для заметок о программировании.",
            "technologies": ["Python", "Django", "django-environ"],
        },
        "status": "beta",
    }
    return render(request, "blog/about.html", context)


def post_list(request):
    q = request.GET.get("q", "").strip()
    cat = request.GET.get("cat", "").strip()

    filtered_posts = [post for post in POSTS if post["is_published"]]

    if cat:
        filtered_posts = [
            post for post in filtered_posts
            if post["category"]["slug"] == cat
        ]

    if q:
        query = q.lower()
        filtered_posts = [
            post for post in filtered_posts
            if query in post["title"].lower()
            or query in post["description"].lower()
        ]

    paginator = Paginator(filtered_posts, 5)
    page_obj = paginator.get_page(request.GET.get("page"))

    context = {
        "title": "Лента публикаций",
        "categories": CATEGORIES,
        "page_obj": page_obj,
        "q": q,
        "cat": cat,
        "total_count": len(filtered_posts),
    }
    return render(request, "blog/post_list.html", context)


def post_detail(request, post_slug):
    post = None
    for item in POSTS:
        if item["is_published"] and item["slug"] == post_slug:
            post = item
            break

    if post is None:
        raise Http404("Публикация не найдена")

    return render(request, "blog/post_detail.html", {"post": post})

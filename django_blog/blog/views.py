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
    published_posts = [post for post in POSTS if post["is_published"]]
    context = {
        "title": "Лента публикаций",
        "categories": CATEGORIES,
        "posts": published_posts,
    }
    return render(request, "blog/post_list.html", context)

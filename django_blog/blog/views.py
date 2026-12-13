from django.shortcuts import render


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
    }
    return render(request, "blog/about.html", context)


from django.contrib.auth import get_user_model
from django.db import transaction

from documents.models import Category, Tag, Document

User = get_user_model()


def generate_data():
    authors = list(User.objects.order_by("id"))

    if not authors:
        raise ValueError("Create at least one user first.")

    if len(authors) < 5:
        print(f"Warning: Only {len(authors)} authors available.")

    # Create categories
    category_names = [
        "Python",
        "Django",
        "JavaScript",
        "Database",
        "Web Development",
    ]

    categories = []

    for name in category_names:
        category, _ = Category.objects.get_or_create(
            name=name,
            defaults={
                "description": f"Documents about {name}."
            },
        )
        categories.append(category)

    # Create tags
    tag_names = [
        "Python",
        "Django",
        "JavaScript",
        "HTML",
        "CSS",
        "PostgreSQL",
        "API",
        "Backend",
        "Frontend",
        "Programming",
    ]

    tags = []

    for name in tag_names:
        tag, _ = Tag.objects.get_or_create(name=name)
        tags.append(tag)

    # Generate documents
    created_count = 0

    with transaction.atomic():
        for i in range(1, 1001):
            author = authors[(i - 1) % len(authors)]
            category = categories[(i - 1) % len(categories)]

            document, created = Document.objects.update_or_create(
                slug=f"sample-document-{i:04d}",
                defaults={
                    "title": f"Sample Document {i}",
                    "body": (
                        f"This is sample document {i} "
                        f"about {category.name}."
                    ),
                    "author": author,
                    "category": category,
                    "is_published": i % 2 == 0,
                    "views": (i * 17) % 5000,
                },
            )

            selected_tags = [
                tags[(i - 1) % len(tags)],
                tags[(i + 2) % len(tags)],
                tags[(i + 5) % len(tags)],
            ]

            document.tag.set(selected_tags)

            if created:
                created_count += 1

    print(f"Successfully generated {created_count} new documents.")
    print(f"Total documents: {Document.objects.count()}")
    print(f"Total categories: {Category.objects.count()}")
    print(f"Total tags: {Tag.objects.count()}")
    print(
        "Different authors used:",
        Document.objects.values("author").distinct().count(),
    )


generate_data()

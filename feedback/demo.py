"""Taqdimot uchun demo rejim. Bazaga hech narsa yozilmaydi.

Yoqish: DEMO_MODE=1 python manage.py runserver
"""

import random

from django.conf import settings


def demo_extra(department_id: int) -> int:
    """Kafedra uchun 2000-5000 oralig'idagi son (sahifa yangilansa o'zgarmaydi)."""
    if not settings.DEMO_MODE:
        return 0
    return random.Random(f"demo-{department_id}").randint(2000, 5000)


def demo_context(request):
    return {"demo_mode": settings.DEMO_MODE}

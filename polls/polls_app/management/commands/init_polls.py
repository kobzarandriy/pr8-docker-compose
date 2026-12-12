from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from django.utils import timezone
from polls_app.models import Question, Choice

class Command(BaseCommand):
    def handle(self, *args, **options):
        if not User.objects.filter(username="admin").exists():
            User.objects.create_superuser("admin", "admin@example.com", "admin")
        if Question.objects.count() == 0:
            data = [
                ("Яку СУБД ви обрали б для нового вебзастосунку?", ["PostgreSQL", "MySQL", "SQLite", "MongoDB"]),
                ("Яку ОС ви використовуєте щодня?", ["Windows 11", "Linux (Ubuntu/Debian)", "macOS"]),
                ("Скільки годин на день ви програмуєте?", ["1–2 години", "3–5 годин", "Більше 5 годин"]),
            ]
            for q_text, choices in data:
                q = Question.objects.create(question_text=q_text, pub_date=timezone.now())
                for c_text in choices:
                    Choice.objects.create(question=q, choice_text=c_text, votes=1)

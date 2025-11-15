from django.utils import timezone

def validate_date(value):
    # Si la date reçue est naïve → on la rend aware
    if value and timezone.is_naive(value):
        value = timezone.make_aware(value)
    return value
import threading
import time

from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import TestModel, LogModel


@receiver(post_save, sender=TestModel)
def test_signal(sender, instance, created, **kwargs):

    print("\n========== SIGNAL STARTED ==========")

    print(
        "Signal Thread ID:",
        threading.get_ident()
    )

    # Question 1 Proof
    # Delay execution by 5 seconds
    time.sleep(5)

    # Question 3 Proof
    LogModel.objects.create(
        message="Created inside signal"
    )

    print("========== SIGNAL FINISHED ==========\n")
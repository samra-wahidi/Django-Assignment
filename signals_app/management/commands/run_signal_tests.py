import threading
import time

from django.core.management.base import BaseCommand
from django.db import transaction

from signals_app.models import (
    TestModel,
    LogModel
)


class Command(BaseCommand):

    help = "Run Django Signal Tests"

    def handle(self, *args, **kwargs):

        print("\n==============================")
        print("QUESTION 1")
        print("Are signals synchronous?")
        print("==============================")

        start = time.time()

        TestModel.objects.create(
            name="Sync Test"
        )

        end = time.time()

        print(
            f"Execution Time: {end-start:.2f} seconds"
        )

        print(
            "\nIf execution takes about 5 seconds,"
            "\nsignal executed synchronously."
        )

        print("\n==============================")
        print("QUESTION 2")
        print("Same Thread?")
        print("==============================")

        print(
            "Caller Thread ID:",
            threading.get_ident()
        )

        TestModel.objects.create(
            name="Thread Test"
        )

        print(
            "\nCompare Caller Thread ID with"
            "\nSignal Thread ID printed above."
        )

        print("\n==============================")
        print("QUESTION 3")
        print("Same Transaction?")
        print("==============================")

        TestModel.objects.all().delete()
        LogModel.objects.all().delete()

        try:

            with transaction.atomic():

                TestModel.objects.create(
                    name="Transaction Test"
                )

                raise Exception(
                    "Rollback Transaction"
                )

        except Exception:
            pass

        print(
            "\nAfter rollback:"
        )

        print(
            "TestModel Count:",
            TestModel.objects.count()
        )

        print(
            "LogModel Count:",
            LogModel.objects.count()
        )

        print(
            "\nIf both counts are 0,"
            "\nsignal ran inside same transaction."
        )
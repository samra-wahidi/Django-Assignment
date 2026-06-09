Django Signals Assignment

 Question 1

Are Django signals synchronous by default?

Answer: YES

Proof:
The signal handler contains time.sleep(5).

When TestModel is created,
execution waits approximately 5 seconds
before returning.

This proves signals execute synchronously.

---

 Question 2

Do Django signals run in the same thread?

Answer: YES

Proof:
threading.get_ident() is printed
inside both caller and signal.

The thread IDs match.

This proves signals run in the same thread.



Question 3

Do Django signals run in the same transaction?

Answer: YES

Proof:
Signal creates a LogModel object.

A transaction.atomic() block creates
TestModel and then raises an exception.

After rollback:

TestModel Count = 0
LogModel Count = 0

Both records disappear.

This proves signal execution occurred
inside the same transaction.
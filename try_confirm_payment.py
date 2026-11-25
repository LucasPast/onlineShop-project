"""Manual test for confirm_payment (US-04)."""
from orders import confirm_payment

for attempt in range(3):
    result = confirm_payment()
    print("Result:", result)
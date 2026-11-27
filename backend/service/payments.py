"""Stripe checkout helper. Requires server-side STRIPE_API_KEY and BASE_URL."""
import os
import stripe

def create_checkout_session(amount: int, currency: str = "usd") -> str:
    api_key = os.getenv("STRIPE_API_KEY")
    base_url = os.getenv("BASE_URL", "").rstrip("/")
    if not api_key:
        raise RuntimeError("STRIPE_API_KEY is not configured")
    if not base_url.startswith("https://"):
        raise RuntimeError("BASE_URL must be a configured HTTPS origin")
    if isinstance(amount, bool) or not isinstance(amount, int) or amount < 50 or amount > 10000000:
        raise ValueError("Amount must be an integer number of cents between 50 and 10000000")
    if not isinstance(currency, str) or len(currency) != 3 or not currency.isalpha():
        raise ValueError("Currency must be a three-letter ISO currency code")

    stripe.api_key = api_key
    session = stripe.checkout.Session.create(
        mode="payment",
        line_items=[{
            "price_data": {
                "currency": currency.lower(),
                "product_data": {"name": "AI App"},
                "unit_amount": amount
            },
            "quantity": 1
        }],
        success_url=f"{base_url}/success?session_id={{CHECKOUT_SESSION_ID}}",
        cancel_url=f"{base_url}/cancel"
    )
    return session.url

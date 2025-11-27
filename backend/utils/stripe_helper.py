import stripe
import os

stripe.api_key = os.getenv("STRIPE_SECRET_KEY", "")

def create_payment_intent(amount: float, currency: str = "usd"):
    """
    Create a Stripe payment intent for processing payments.
    
    Args:
        amount: Payment amount in dollars
        currency: Currency code (default: usd)
    
    Returns:
        PaymentIntent object
    """
    try:
        intent = stripe.PaymentIntent.create(
            amount=int(amount * 100),  # Convert to cents
            currency=currency,
            payment_method_types=["card"],
        )
        return intent
    except stripe.error.StripeError as e:
        raise Exception(f"Stripe error: {str(e)}")

def confirm_payment_intent(payment_intent_id: str):
    """
    Confirm a payment intent.
    
    Args:
        payment_intent_id: Stripe payment intent ID
    
    Returns:
        Confirmed PaymentIntent object
    """
    try:
        intent = stripe.PaymentIntent.confirm(payment_intent_id)
        return intent
    except stripe.error.StripeError as e:
        raise Exception(f"Stripe error: {str(e)}")

def get_payment_intent(payment_intent_id: str):
    """
    Retrieve a payment intent by ID.
    
    Args:
        payment_intent_id: Stripe payment intent ID
    
    Returns:
        PaymentIntent object
    """
    try:
        intent = stripe.PaymentIntent.retrieve(payment_intent_id)
        return intent
    except stripe.error.StripeError as e:
        raise Exception(f"Stripe error: {str(e)}")


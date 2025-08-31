import os

INTASEND_API_KEY = os.getenv('INTASEND_API_KEY')


def create_payment_request(user_id, amount):
    # Stub: replace with IntaSend HTTP API calls
    return {
        'provider': 'IntaSend',
        'amount': amount,
        'checkout_url': f'https://intasend.fake/checkout?user={user_id}&amt={amount}',
        'status': 'created'
    }


def verify_payment(provider_ref):
    # Stubbed verification logic
    return True

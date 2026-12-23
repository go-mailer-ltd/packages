import requests

BASE_URL = 'https://api.go-mailer.com/v1'
TIMEOUT_SECONDS = 30


def post(api_key, path, body, idempotency_key=None):
    if not api_key:
        raise Exception('API key is required.')

    headers = {'Authorization': f'Bearer {api_key}'}
    if idempotency_key:
        headers['Idempotency-Key'] = idempotency_key

    return requests.post(f'{BASE_URL}{path}', json=body, headers=headers, timeout=TIMEOUT_SECONDS)

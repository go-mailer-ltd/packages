from .request import post


class WhatsApp:
    def __init__(self, api_key):
        self.api_key = api_key

    def send(self, code, to, context=None, tracking_id=None, idempotency_key=None):
        if not code:
            raise Exception('Template code is required.')
        if not to:
            raise Exception('Recipient phone number is required.')

        body = {'code': code, 'to': to, 'context': context or {}}
        if tracking_id:
            body['tracking_id'] = tracking_id
        return post(self.api_key, '/whatsapp', body, idempotency_key)

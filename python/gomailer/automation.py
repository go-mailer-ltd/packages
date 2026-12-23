from .request import post


class Automation:
    def __init__(self, api_key):
        self.api_key = api_key

    def trigger_event(self, event_code, contact_email, context=None, idempotency_key=None):
        if not event_code:
            raise Exception('Event code is required.')
        if not contact_email:
            raise Exception('Contact email is required.')

        body = {
            'event_code': event_code,
            'contact_email': contact_email,
            'context': context or {}
        }
        return post(self.api_key, '/automations', body, idempotency_key)

from .request import post


class Contacts:
    def __init__(self, api_key):
        self.api_key = api_key

    def synchronize(self, email, data=None, idempotency_key=None):
        if not email:
            raise Exception('Email must be specified.')
        if not data:
            raise Exception('User data must be specified.')

        return post(self.api_key, '/contacts', {**data, 'email': email}, idempotency_key)

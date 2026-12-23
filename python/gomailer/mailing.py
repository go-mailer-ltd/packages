from .request import post


class Mailing:
    def __init__(self, api_key):
        self.api_key = api_key

    def send_transactional_email(self, template_code, recipient_email, data=None, html_markup='', attachments=None, bcc='', idempotency_key=None):
        if not template_code:
            raise Exception('Template code is required.')
        if not recipient_email:
            raise Exception('Recipient email is required.')

        body = {
            'template_code': template_code,
            'recipient_email': recipient_email,
            'data': data or {},
            'html': html_markup,
            'attachments': attachments or [],
            'bcc': bcc
        }
        return post(self.api_key, '/transactionals', body, idempotency_key)

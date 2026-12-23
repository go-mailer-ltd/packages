import unittest
from unittest.mock import patch

from gomailer import Client


class ClientTest(unittest.TestCase):
    def setUp(self):
        patcher = patch('gomailer.request.requests.post')
        self.post = patcher.start()
        self.addCleanup(patcher.stop)
        self.client = Client('KEY')

    def test_calls_each_endpoint_with_the_key(self):
        self.client.contacts().synchronize('a@x.com', {'firstname': 'Ada'})
        self.client.automation().trigger_event('signed_up', 'a@x.com')
        self.client.mailing().send_transactional_email('HI', 'a@x.com')
        self.client.sms().send('HI', '2348000000000')
        self.client.whatsapp().send('HI', '2348000000000', {'name': 'Ada'})

        urls = [call.args[0] for call in self.post.call_args_list]
        paths = ['contacts', 'automations', 'transactionals', 'sms', 'whatsapp']
        self.assertEqual(urls, [f'https://api.go-mailer.com/v1/{path}' for path in paths])
        for call in self.post.call_args_list:
            self.assertEqual(call.kwargs['headers'], {'Authorization': 'Bearer KEY'})
            self.assertTrue(call.kwargs['timeout'])

    def test_leaves_the_callers_data_alone(self):
        data = {'firstname': 'Ada'}
        self.client.contacts().synchronize('a@x.com', data)
        self.assertEqual(data, {'firstname': 'Ada'})

    def test_sends_an_idempotency_key_when_given_one(self):
        self.client.sms().send('HI', '234', idempotency_key='order-1')
        self.assertEqual(self.post.call_args.kwargs['headers']['Idempotency-Key'], 'order-1')


if __name__ == '__main__':
    unittest.main()

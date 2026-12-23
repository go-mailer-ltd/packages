from .automation import Automation
from .contacts import Contacts
from .mailing import Mailing
from .sms import SMS
from .whatsapp import WhatsApp


class Client:
    def __init__(self, api_key):
        self.api_key = api_key

    def automation(self):
        return Automation(self.api_key)

    def contacts(self):
        return Contacts(self.api_key)

    def mailing(self):
        return Mailing(self.api_key)

    def sms(self):
        return SMS(self.api_key)

    def whatsapp(self):
        return WhatsApp(self.api_key)

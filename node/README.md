## **The Go-Mailer Node utility Package**
<hr>
The Node API utility library for the Go-Mailer marketing platform.

This package enables API transactions to the Go-Mailer servers for faster and seamless inter-application communications. It enables you to:
* Synchronize your contact data with Go-Mailer.
* Notify Go-Mailer of any events that occur on your application.
* Send out transactional emails through Go-Mailer.



### **Installation**
<hr>

The API client can be installed using Yarn or NPM.

```
yarn add @go-mailer/go-mailer
```
or

```
npm install @go-mailer/go-mailer
```

### **Basic Usage**
<hr>

Use your **private API key**, from Settings > Developer in your Go-Mailer account. Keep it on your server: never put it in a website or app.

```js
const { Client } = require('@go-mailer/go-mailer');

const client = new Client('YOUR_PRIVATE_API_KEY');
```

#### **Synchronize contacts**
Creates the contact, or updates the one with this email address. You can store any custom attribute.

```js
const response = await client.contacts().synchronize('johndoe@example.com', {
  firstname: 'John',
  lastname: 'Doe',
  plan: 'gold'
});
```

[Contacts reference](https://go-mailer.com/developers/reference/contacts)

#### **Send a transactional email**
The recipient doesn't have to be a contact.

```js
await client.mailing().sendTransactionalEmail({
  template_code: 'BIRTHDAY_EMAIL',
  recipient_email: 'johndoe@example.com',
  data: { firstname: 'John' }
});
```

[Transactional email reference](https://go-mailer.com/developers/reference/transactionals)

#### **Send a transactional SMS or WhatsApp message**
```js
await client.sms().send({ code: 'BIRTHDAY_SMS', to: '234xxxxxxxxxx', context: { firstname: 'John' } });
await client.whatsapp().send({ code: 'ORDER_SHIPPED', to: '234xxxxxxxxxx', context: { firstname: 'John' } });
```

[SMS reference](https://go-mailer.com/developers/reference/sms) and [WhatsApp reference](https://go-mailer.com/developers/reference/whatsapp)

#### **Notify Go-Mailer of an event**
Starts the automations listening for the event. An event code that doesn't exist yet is created.

```js
await client.automation().triggerEvent('makes_purchase', 'johndoe@example.com', { item: 'iPhone' });
```

[Automation events reference](https://go-mailer.com/developers/reference/automations)

#### **Retry safely**
Pass an idempotency key, any text unique to the operation such as your order ID. If you repeat the call with the same key within 24 hours, the message is sent only once.

```js
await client.sms().send(message, { idempotency_key: 'order-10293' });
```

### **Errors**
<hr>

A refused request rejects with an axios error. The reason is in `error.response.data.error`.

### **License**
<hr>

MIT license. See the [LICENSE](https://github.com/printu/customerio/blob/master/LICENSE) file for more details.

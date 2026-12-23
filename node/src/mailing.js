const { post } = require("./request");

class Mailing {
  constructor(api_key) {
    this.api_key = api_key;
  }

  async sendTransactionalEmail(
    { template_code, recipient_email, data = {}, html, html_markup = "", bcc = "", attachments = [] },
    options = {}
  ) {
    if (!template_code) throw new Error("Template code is required.");
    if (!recipient_email) throw new Error("Recipient email is required.");

    const body = { template_code, recipient_email, data, html: html || html_markup, bcc, attachments };
    return post(this.api_key, "/transactionals", body, options);
  }
}

module.exports = { Mailing };

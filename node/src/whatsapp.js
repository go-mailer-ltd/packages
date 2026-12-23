const { post } = require("./request");

class WhatsApp {
  constructor(api_key) {
    this.api_key = api_key;
  }

  async send({ code, to, context = {}, tracking_id }, options = {}) {
    if (!code) throw new Error("Template code is required.");
    if (!to) throw new Error("Recipient phone number is required.");

    return post(this.api_key, "/whatsapp", { code, to, context, tracking_id }, options);
  }
}

module.exports = { WhatsApp };

const { post } = require("./request");

class Automation {
  constructor(api_key) {
    this.api_key = api_key;
  }

  async triggerEvent(event_code, user_email, context = {}, options = {}) {
    if (!event_code) throw new Error("Event code is required.");
    if (!user_email) throw new Error("User email is required.");

    return post(this.api_key, "/automations", { event_code, contact_email: user_email, context }, options);
  }
}

module.exports = { Automation };

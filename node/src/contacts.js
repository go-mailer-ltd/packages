const { post } = require("./request");

class Contact {
  constructor(api_key) {
    this.api_key = api_key;
  }

  async synchronize(email, data = {}, options = {}) {
    if (!email) throw new Error("User email is required.");
    if (!Object.keys(data).length) throw new Error("User data is empty.");

    return post(this.api_key, "/contacts", { ...data, email }, options);
  }
}

module.exports = { Contact };

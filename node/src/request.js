const axios = require("axios");

const BASE_URL = "https://api.go-mailer.com/v1";
const TIMEOUT_MS = 30000;

const post = async (api_key, path, body, { idempotency_key } = {}) => {
  if (!api_key) throw new Error("API key is required.");

  const headers = { Authorization: `Bearer ${api_key}` };
  if (idempotency_key) headers["Idempotency-Key"] = idempotency_key;

  const { data } = await axios.post(`${BASE_URL}${path}`, body, { headers, timeout: TIMEOUT_MS });
  return data;
};

module.exports = { post };

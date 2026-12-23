const { beforeEach, it } = require("node:test");
const assert = require("node:assert/strict");
const axios = require("axios");
const { Client, GMClient } = require("../index");

let calls = [];
axios.post = async (url, body, config) => {
  calls.push({ url, body, config });
  return { data: { status_code: 200 } };
};
beforeEach(() => {
  calls = [];
});

it("calls each endpoint with the client's key", async () => {
  const client = new Client("KEY");
  await client.contacts().synchronize("a@x.com", { firstname: "Ada" });
  await client.automation().triggerEvent("signed_up", "a@x.com");
  await client.mailing().sendTransactionalEmail({ template_code: "HI", recipient_email: "a@x.com", html: "<p>Hi</p>" });
  await client.sms().send({ code: "HI", to: "2348000000000" });
  const response = await client.whatsapp().send({ code: "HI", to: "2348000000000", context: { name: "Ada" } });

  assert.equal(response.status_code, 200);
  assert.deepEqual(
    calls.map(({ url }) => url),
    ["contacts", "automations", "transactionals", "sms", "whatsapp"].map((path) => `https://api.go-mailer.com/v1/${path}`)
  );
  assert.ok(calls.every(({ config }) => config.headers.Authorization === "Bearer KEY" && config.timeout > 0));
  assert.deepEqual(calls[0].body, { email: "a@x.com", firstname: "Ada" });
  assert.equal(calls[2].body.html, "<p>Hi</p>");
});

it("sends an idempotency key when given one", async () => {
  await new Client("KEY").sms().send({ code: "HI", to: "234" }, { idempotency_key: "order-1" });
  assert.equal(calls[0].config.headers["Idempotency-Key"], "order-1");
});

it("refuses a call without a key, and accepts one set later", async () => {
  await assert.rejects(GMClient.contacts().synchronize("a@x.com", { firstname: "Ada" }), /API key/);
  GMClient.setAPIKey("LATER");
  await GMClient.contacts().synchronize("a@x.com", { firstname: "Ada" });
  assert.equal(calls[0].config.headers.Authorization, "Bearer LATER");
});

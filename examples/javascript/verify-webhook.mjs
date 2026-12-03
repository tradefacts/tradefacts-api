// Verify TradeFacts webhook deliveries (Business plan).
// Header: X-TradeFacts-Signature: sha256=<hex HMAC-SHA256 of the raw body, keyed with your secret>
//
//   node verify-webhook.mjs      # runs a self-check

import crypto from "node:crypto";

export function verifyTradeFactsSignature(rawBody, secret, header) {
  const expected = Buffer.from(
    "sha256=" + crypto.createHmac("sha256", secret).update(rawBody).digest("hex")
  );
  const given = Buffer.from(header || "");
  // timingSafeEqual throws on different lengths, so check length first
  return given.length === expected.length && crypto.timingSafeEqual(given, expected);
}

// Express example (the raw body is needed, so don't JSON-parse before verifying):
//
// import express from "express";
// const app = express();
// app.post("/hooks/tradefacts", express.raw({ type: "application/json" }), (req, res) => {
//   if (!verifyTradeFactsSignature(req.body, process.env.TRADEFACTS_SECRET, req.get("X-TradeFacts-Signature")))
//     return res.sendStatus(400);
//   const payload = JSON.parse(req.body); // { source: "US"|"CA"|"MX", event: "tariff_change", changes: [...] }
//   payload.changes.forEach((c) => console.log(c));
//   res.sendStatus(200); // answer 2xx quickly; deliveries are retried 3 times otherwise
// });
// app.listen(3000);

if (import.meta.url === `file://${process.argv[1]}`) {
  const body = Buffer.from('{"source":"US","event":"tariff_change","change_count":0,"changes":[]}');
  const secret = "example-secret-1234";
  const good = "sha256=" + crypto.createHmac("sha256", secret).update(body).digest("hex");
  console.assert(verifyTradeFactsSignature(body, secret, good), "good signature rejected");
  console.assert(!verifyTradeFactsSignature(body, secret, "sha256=00"), "short signature accepted");
  console.assert(!verifyTradeFactsSignature(Buffer.concat([body, Buffer.from(" ")]), secret, good), "changed body accepted");
  console.log("signature check OK");
}

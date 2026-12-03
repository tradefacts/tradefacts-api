"""Verify TradeFacts webhook deliveries (Business plan).

Each delivery is a POST with JSON body and an `X-TradeFacts-Signature` header:
    sha256=<hex HMAC-SHA256 of the raw request body, keyed with your webhook secret>

Register an endpoint (secret: 16+ characters you choose):
    curl -X POST https://tradefacts.io/api/webhook/register \
      -H "X-API-Key: $TRADEFACTS_API_KEY" -H "Content-Type: application/json" \
      -d '{"url":"https://your-app.example/hooks/tradefacts","secret":"your-secret-min-16-chars"}'

Run this file to check the function against a known value:
    python verify_webhook.py
"""
import hashlib
import hmac


def verify_tradefacts_signature(raw_body: bytes, secret: str, header: str) -> bool:
    expected = "sha256=" + hmac.new(secret.encode(), raw_body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, header or "")


# Flask example:
#
# from flask import Flask, request, abort
# app = Flask(__name__)
# SECRET = "your-secret-min-16-chars"
#
# @app.post("/hooks/tradefacts")
# def tradefacts_hook():
#     if not verify_tradefacts_signature(request.get_data(), SECRET,
#                                        request.headers.get("X-TradeFacts-Signature", "")):
#         abort(400)
#     payload = request.get_json()   # {"source": "US"|"CA"|"MX", "event": "tariff_change", "changes": [...]}
#     for change in payload["changes"]:
#         print(change)
#     return "", 200   # answer 2xx quickly; deliveries are retried 3 times otherwise

if __name__ == "__main__":
    body = b'{"source":"US","event":"tariff_change","change_count":0,"changes":[]}'
    secret = "example-secret-1234"
    good = "sha256=" + hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    assert verify_tradefacts_signature(body, secret, good)
    assert not verify_tradefacts_signature(body, secret, "sha256=00")
    assert not verify_tradefacts_signature(body + b" ", secret, good)
    print("signature check OK")

# TradeFacts API — examples

[TradeFacts](https://tradefacts.io) serves the official North American tariff schedules as JSON, refreshed nightly from the government sources:

| Country | Schedule | Source |
|---|---|---|
| United States | Harmonized Tariff Schedule (HTS) | USITC |
| Canada | Customs Tariff, with every preferential column (CUSMA/UST, CETA, CPTPP, UK and more) | CBSA |
| Mexico | TIGIE | SNICE |

US records include the Chapter 99 additional-duty cross-references from USITC footnotes (Section 232, 301, 338 and others) and flag headings USITC still lists but that are no longer in force. A free **Tariff Monitor** tracks US tariff actions: Federal Register documents (including those on public inspection, before they publish), CBP CSMS messages and antidumping/countervailing duty notices.

This repository holds copy-paste examples, MCP client configs and a Postman collection. The full reference is at **https://tradefacts.io/docs.html** (OpenAPI: https://tradefacts.io/openapi.json).

## Get a key

A free key (US/CA/MX lookup and search, 500 calls a month, no card) is shown on screen at https://tradefacts.io/contact.html. Send it in the `X-API-Key` header. Paid plans: https://tradefacts.io/pricing.html.

No key needed for:
- the demo search: `GET https://tradefacts.io/api/demo/search?q=copper%20wire`
- the Tariff Monitor JSON: `GET https://tradefacts.io/api/fr-monitor.json` (CC-BY-4.0)
- the MCP server for AI assistants (below)

## Quick start

```bash
export TRADEFACTS_API_KEY=your_key

# US: one HTS code
curl -H "X-API-Key: $TRADEFACTS_API_KEY" https://tradefacts.io/api/hts/8541.42.00

# Canada: search, then the MFN and preferential rates
curl -H "X-API-Key: $TRADEFACTS_API_KEY" "https://tradefacts.io/api/ca/search?q=maple%20syrup"

# Mexico: search in Spanish
curl -H "X-API-Key: $TRADEFACTS_API_KEY" "https://tradefacts.io/api/mx/search?q=jarabe%20de%20arce"
```

Python SDK (single file, needs `requests`): https://tradefacts.io/tradefacts.py — see [Python SDK](https://tradefacts.io/docs.html#python-sdk).

More in [`examples/`](examples):

| File | What it does | Key? |
|---|---|---|
| [`examples/curl.sh`](examples/curl.sh) | Every lookup and search endpoint with curl | Yes |
| [`examples/python/compare_countries.py`](examples/python/compare_countries.py) | Search one product in the US, Canada and Mexico and print the rates side by side | Yes |
| [`examples/python/tariff_monitor.py`](examples/python/tariff_monitor.py) | Recent US tariff actions from the public Tariff Monitor feed | No |
| [`examples/python/verify_webhook.py`](examples/python/verify_webhook.py) | Verify the `X-TradeFacts-Signature` header on webhook deliveries (Business plan) | — |
| [`examples/javascript/compare-countries.mjs`](examples/javascript/compare-countries.mjs) | The country comparison in Node 18+ (built-in `fetch`) | Yes |
| [`examples/javascript/verify-webhook.mjs`](examples/javascript/verify-webhook.mjs) | Webhook signature check in Node | — |

## Endpoints

Base URL `https://tradefacts.io`, header `X-API-Key`.

| Endpoint | What | Plan |
|---|---|---|
| `GET /api/hts/{code}` | US HTS record (dots optional) | All |
| `GET /api/search?q=` | US full-text search | All |
| `GET /api/ca/{code}` | Canadian tariff item | All |
| `GET /api/ca/search?q=` | Canadian search | All |
| `GET /api/mx/{code}` | Mexican fracción arancelaria | All |
| `GET /api/mx/search?q=` | Mexican search (Spanish) | All |
| `GET /api/chapter/{n}`, `GET /api/changes` | US chapter listing, US change log | Developer, Business |
| `GET /api/ca/chapter/{n}`, `/api/ca/ust`, `/api/ca/changelog` | Canadian chapters, US-preference filter, change log | Business |
| `GET /api/mx/chapter/{n}`, `/api/mx/changelog` | Mexican chapters, change log | Business |
| `GET /api/overlay`, `/api/overlay/{code}` | Provisional Chapter 99 rates from new Federal Register documents, before USITC adds them | Business |
| `POST /api/webhook/register` | Signed nightly change notifications (US, Canada, Mexico); optional `watchlist` | Business |
| `POST /api/webhook/watchlist`, `GET /api/webhook/config` | Limit webhooks to a list of code prefixes; view your webhook settings | Business |
| `GET /api/bulk`, `GET /api/bulk/{us\|ca\|mx}?format=json\|csv` | Whole schedule as one gzip file, rebuilt nightly | Business |

Errors: `401` no or bad key, `403` endpoint not in your plan, `404` code not found, `429` rate limit (5 calls/second) or monthly allowance reached.

## AI assistants (MCP)

`https://tradefacts.io/mcp` is a read-only [Model Context Protocol](https://modelcontextprotocol.io) server. **No key, no account.** Seven tools: `search_us_hts`, `lookup_us_hts`, `search_canada_tariff`, `lookup_canada_tariff`, `search_mexico_tariff`, `lookup_mexico_tariff`, `recent_tariff_actions`.

- **Claude:** add it from the connector directory — [TradeFacts on Claude](https://claude.ai/directory/tradefacts) — or as a custom connector with the URL above.
- **Claude Code:** `claude mcp add --transport http tradefacts https://tradefacts.io/mcp`
- **Cursor:** [`mcp/cursor-mcp.json`](mcp/cursor-mcp.json) → `.cursor/mcp.json`
- **VS Code:** [`mcp/vscode-mcp.json`](mcp/vscode-mcp.json) → `.vscode/mcp.json`
- Also in the [official MCP Registry](https://registry.modelcontextprotocol.io/v0/servers?search=io.tradefacts/tariff-data) as `io.tradefacts/tariff-data`.

Fair use: 300 calls a minute per caller.

## Postman

Import [`postman/TradeFacts.postman_collection.json`](postman/TradeFacts.postman_collection.json), then set the collection variable `apiKey`.

## Notes

- Rates are as published by the government source. Verify with the customs authority before filing.
- Tariff schedules change often; TradeFacts reloads all three every night (US 02:00, Canada 02:30, Mexico 03:00 UTC) and validates each load before it goes live.
- Questions: info@tradefacts.io

## License

The example code in this repository is MIT licensed (see [LICENSE](LICENSE)). The Tariff Monitor JSON is CC-BY-4.0. API data is subject to the [TradeFacts terms](https://tradefacts.io/terms.html).
# TradeFacts API — examples

[TradeFacts](https://tradefacts.io) serves the official North American tariff schedules as JSON, refreshed nightly from the government sources:

| Country | Schedule | Source |
|---|---|---|
| United States | Harmonized Tariff Schedule (HTS) | USITC |
| Canada | Customs Tariff, with every preferential column (CUSMA/UST, CETA, CPTPP, UK and more) | CBSA |
| Mexico | TIGIE | SNICE |

US records include the Chapter 99 additional-duty cross-references from USITC footnotes (Section 232, 301, 338 and others) and flag headings USITC still lists but that are no longer in force. A free **Tariff Monitor** tracks US tariff actions: Federal Register documents (including those on public inspection, before they publish), CBP CSMS messages and antidumping/countervailing duty notices.

This repository holds copy-paste examples, MCP client configs and a Postman collection. The full reference is at **https://tradefacts.io/docs.html** (OpenAPI: https://tradefacts.io/openapi.json).

## Get a key

A free key (US/CA/MX lookup and search, 500 calls a month, no card) is shown on screen at https://tradefacts.io/contact.html. Send it in the `X-API-Key` header. Paid plans: https://tradefacts.io/pricing.html.

No key needed for:
- the demo search: `GET https://tradefacts.io/api/demo/search?q=copper%20wire`
- the Tariff Monitor JSON: `GET https://tradefacts.io/api/fr-monitor.json` (CC-BY-4.0)
- the MCP server for AI assistants (below)

## Quick start

```bash
export TRADEFACTS_API_KEY=your_key

# US: one HTS code
curl -H "X-API-Key: $TRADEFACTS_API_KEY" https://tradefacts.io/api/hts/8541.42.00

# Canada: search, then the MFN and preferential rates
curl -H "X-API-Key: $TRADEFACTS_API_KEY" "https://tradefacts.io/api/ca/search?q=maple%20syrup"

# Mexico: search in Spanish
curl -H "X-API-Key: $TRADEFACTS_API_KEY" "https://tradefacts.io/api/mx/search?q=jarabe%20de%20arce"
```

Python SDK (single file, needs `requests`): https://tradefacts.io/tradefacts.py — see [Python SDK](https://tradefacts.io/docs.html#python-sdk).

More in [`examples/`](examples):

| File | What it does | Key? |
|---|---|---|
| [`examples/curl.sh`](examples/curl.sh) | Every lookup and search endpoint with curl | Yes |
| [`examples/python/compare_countries.py`](examples/python/compare_countries.py) | Search one product in the US, Canada and Mexico and print the rates side by side | Yes |
| [`examples/python/tariff_monitor.py`](examples/python/tariff_monitor.py) | Recent US tariff actions from the public Tariff Monitor feed | No |
| [`examples/python/verify_webhook.py`](examples/python/verify_webhook.py) | Verify the `X-TradeFacts-Signature` header on webhook deliveries (Business plan) | — |
| [`examples/javascript/compare-countries.mjs`](examples/javascript/compare-countries.mjs) | The country comparison in Node 18+ (built-in `fetch`) | Yes |
| [`examples/javascript/verify-webhook.mjs`](examples/javascript/verify-webhook.mjs) | Webhook signature check in Node | — |

## Endpoints

Base URL `https://tradefacts.io`, header `X-API-Key`.

| Endpoint | What | Plan |
|---|---|---|
| `GET /api/hts/{code}` | US HTS record (dots optional) | All |
| `GET /api/search?q=` | US full-text search | All |
| `GET /api/ca/{code}` | Canadian tariff item | All |
| `GET /api/ca/search?q=` | Canadian search | All |
| `GET /api/mx/{code}` | Mexican fracción arancelaria | All |
| `GET /api/mx/search?q=` | Mexican search (Spanish) | All |
| `GET /api/chapter/{n}`, `GET /api/changes` | US chapter listing, US change log | Developer, Business |
| `GET /api/ca/chapter/{n}`, `/api/ca/ust`, `/api/ca/changelog` | Canadian chapters, US-preference filter, change log | Business |
| `GET /api/mx/chapter/{n}`, `/api/mx/changelog` | Mexican chapters, change log | Business |
| `GET /api/overlay`, `/api/overlay/{code}` | Provisional Chapter 99 rates from new Federal Register documents, before USITC adds them | Business |
| `POST /api/webhook/register` | Signed nightly change notifications | Business |

Errors: `401` no or bad key, `403` endpoint not in your plan, `404` code not found, `429` rate limit (5 calls/second) or monthly allowance reached.

## AI assistants (MCP)

`https://tradefacts.io/mcp` is a read-only [Model Context Protocol](https://modelcontextprotocol.io) server. **No key, no account.** Seven tools: `search_us_hts`, `lookup_us_hts`, `search_canada_tariff`, `lookup_canada_tariff`, `search_mexico_tariff`, `lookup_mexico_tariff`, `recent_tariff_actions`.

- **Claude:** add it from the connector directory — [TradeFacts on Claude](https://claude.ai/directory/tradefacts) — or as a custom connector with the URL above.
- **Claude Code:** `claude mcp add --transport http tradefacts https://tradefacts.io/mcp`
- **Cursor:** [`mcp/cursor-mcp.json`](mcp/cursor-mcp.json) → `.cursor/mcp.json`
- **VS Code:** [`mcp/vscode-mcp.json`](mcp/vscode-mcp.json) → `.vscode/mcp.json`
- Also in the [official MCP Registry](https://registry.modelcontextprotocol.io/v0/servers?search=io.tradefacts/tariff-data) as `io.tradefacts/tariff-data`.

Fair use: 300 calls a minute per caller.

## Postman

Import [`postman/TradeFacts.postman_collection.json`](postman/TradeFacts.postman_collection.json), then set the collection variable `apiKey`.

## Notes

- Rates are as published by the government source. Verify with the customs authority before filing.
- Tariff schedules change often; TradeFacts reloads all three every night (US 02:00, Canada 02:30, Mexico 03:00 UTC) and validates each load before it goes live.
- Questions: info@tradefacts.io

## License

The example code in this repository is MIT licensed (see [LICENSE](LICENSE)). The Tariff Monitor JSON is CC-BY-4.0. API data is subject to the [TradeFacts terms](https://tradefacts.io/terms.html).

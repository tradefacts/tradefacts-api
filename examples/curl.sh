#!/usr/bin/env bash
# TradeFacts API with curl. Set TRADEFACTS_API_KEY first (free key: https://tradefacts.io/contact.html).
set -euo pipefail
: "${TRADEFACTS_API_KEY:?set TRADEFACTS_API_KEY}"
BASE=https://tradefacts.io
H="X-API-Key: $TRADEFACTS_API_KEY"

echo "--- US: HTS record (photovoltaic cells)"
curl -s -H "$H" "$BASE/api/hts/8541.42.00"; echo

echo "--- US: which Chapter 99 duties apply from China (Developer and Business plans; a Free key gets 403)"
curl -s -H "$H" "$BASE/api/origin/8541.42.00?country=CN"; echo

echo "--- US: search"
curl -s -H "$H" "$BASE/api/search?q=copper%20wire"; echo

echo "--- Canada: tariff item (maple sugar and maple syrup)"
curl -s -H "$H" "$BASE/api/ca/1702.20.00"; echo

echo "--- Canada: search"
curl -s -H "$H" "$BASE/api/ca/search?q=maple%20syrup"; echo

echo "--- Mexico: fraccion arancelaria"
curl -s -H "$H" "$BASE/api/mx/1702.20.01"; echo

echo "--- Mexico: search (Spanish)"
curl -s -H "$H" "$BASE/api/mx/search?q=jarabe%20de%20arce"; echo

echo "--- No key: demo search and Tariff Monitor"
curl -s "$BASE/api/demo/search?q=maple%20syrup"; echo
curl -s "$BASE/api/fr-monitor.json" | head -c 600; echo

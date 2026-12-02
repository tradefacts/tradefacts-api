// Search one product in the US, Canadian and Mexican tariff schedules and print the rates.
//
//   export TRADEFACTS_API_KEY=your_key     # free key: https://tradefacts.io/contact.html
//   node compare-countries.mjs "maple syrup" "jarabe de arce"
//
// Node 18+ (built-in fetch). The Mexican schedule is in Spanish, so it takes its own search words.

const BASE = "https://tradefacts.io";
const key = process.env.TRADEFACTS_API_KEY;
if (!key) throw new Error("set TRADEFACTS_API_KEY");

async function get(path, params = {}) {
  const url = `${BASE}${path}?${new URLSearchParams(params)}`;
  const res = await fetch(url, { headers: { "X-API-Key": key } });
  if (!res.ok) throw new Error(`${res.status} ${await res.text()}`);
  return res.json();
}

const english = process.argv[2] ?? "maple syrup";
const spanish = process.argv[3] ?? "jarabe de arce";

const [us, ca, mx] = await Promise.all([
  get("/api/search", { q: english }),
  get("/api/ca/search", { q: english }),
  get("/api/mx/search", { q: spanish }),
]);

console.log(`United States (HTS) - '${english}'`);
for (const r of us.results.slice(0, 5))
  console.log(`  ${r.htsno.padEnd(14)} general ${(r.general || "-").padEnd(8)} column 2 ${(r.other || "-").padEnd(6)} ${r.description.slice(0, 60)}`);

console.log(`\nCanada (Customs Tariff) - '${english}'`);
for (const r of ca.results.slice(0, 5)) {
  const p = r.preferential ?? {};
  console.log(`  ${r.tariff.padEnd(14)} MFN ${(r.mfn || "-").padEnd(6)} CUSMA-US ${(p.UST ?? "-").padEnd(6)} CUSMA-MX ${(p.MXT ?? "-").padEnd(6)} ${r.description.slice(0, 50)}`);
}

console.log(`\nMexico (TIGIE) - '${spanish}'`);
for (const r of mx.results.slice(0, 5))
  console.log(`  ${r.fraccion.padEnd(14)} import duty ${String(r.igi).padEnd(5)} export duty ${String(r.ige).padEnd(5)} ${r.description.slice(0, 50)}`);

// Totals for an orders CSV — the JavaScript version of order_tracker.py.
// Usage: node totals.js data/day-1-orders.csv
// No dependencies; reads the file, splits the lines, and prints the same
// summary: grand total, totals by customer, totals by item, largest order.
const fs = require("fs");

function summarise(path) {
  const lines = fs.readFileSync(path, "utf8").trim().split("\n");
  const header = lines[0].split(",");
  const qtyIdx = header.indexOf("Qty");
  const priceIdx = header.indexOf("Price");
  const customerIdx = header.indexOf("Customer");
  const itemIdx = header.indexOf("Item");

  const byCustomer = {};
  const byItem = {};
  let grandTotal = 0;
  let largest = null;

  for (const line of lines.slice(1)) {
    if (!line.trim()) continue;
    const cols = line.split(",");
    const total = parseInt(cols[qtyIdx], 10) * parseFloat(cols[priceIdx]);
    const customer = cols[customerIdx].trim();
    const item = cols[itemIdx].trim();
    byCustomer[customer] = (byCustomer[customer] || 0) + total;
    byItem[item] = (byItem[item] || 0) + total;
    grandTotal += total;
    if (!largest || total > largest.total) largest = { customer, item, total };
  }
  return { byCustomer, byItem, grandTotal, largest, orderCount: lines.length - 1 };
}

if (require.main === module) {
  const path = process.argv[2];
  if (!path) {
    console.log("Usage: node totals.js <orders.csv>");
    process.exit(1);
  }
  const s = summarise(path);
  console.log(`Orders: ${s.orderCount}`);
  console.log(`Grand total: ${s.grandTotal.toFixed(2)}`);
  console.log("\nBy customer (largest first):");
  Object.entries(s.byCustomer)
    .sort((a, b) => b[1] - a[1])
    .forEach(([name, total]) => console.log(`  ${name}: ${total.toFixed(2)}`));
  console.log("\nBy item (largest first):");
  Object.entries(s.byItem)
    .sort((a, b) => b[1] - a[1])
    .forEach(([name, total]) => console.log(`  ${name}: ${total.toFixed(2)}`));
  if (s.largest) {
    console.log(`\nLargest order: ${s.largest.customer} — ${s.largest.item} — ${s.largest.total.toFixed(2)}`);
  }
}

module.exports = { summarise };

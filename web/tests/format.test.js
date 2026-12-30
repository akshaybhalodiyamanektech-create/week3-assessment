import assert from "node:assert/strict";
import { test } from "node:test";
import { formatRupees, statusLabel } from "../format.js";

test("formats paise as rupees with Indian grouping", () => {
  assert.equal(formatRupees(12345650), "₹1,23,456.50");
});

test("rejects money that is not integer paise", () => {
  assert.throws(() => formatRupees(199.5), TypeError);
});

test("shows a readable status", () => {
  assert.equal(statusLabel("shipped"), "On the way");
});

test("rejects an unknown status", () => {
  assert.throws(() => statusLabel("lost"), RangeError);
});

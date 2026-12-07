import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { evaluateGrimRow } from "./grim.mjs";

const golden = JSON.parse(
  readFileSync(new URL("./golden_vectors.json", import.meta.url), "utf8"),
);

test(`matches Python Decimal GRIM engine across all ${golden.count} golden vectors`, () => {
  assert.ok(golden.vectors.length === 244);
  for (const vector of golden.vectors) {
    const result = evaluateGrimRow({
      meanText: vector.meanText,
      nText: String(vector.n),
    });
    assert.notEqual(result.status, "invalid", `Failed to parse ${vector.meanText} n=${vector.n}`);
    assert.equal(result.scale, vector.scale, `scale mismatch for ${vector.meanText} n=${vector.n}`);
    assert.equal(result.possible, vector.possible, `possible mismatch for ${vector.meanText} n=${vector.n}`);
    assert.equal(result.lowerSum, vector.lowerSum, `lowerSum mismatch for ${vector.meanText} n=${vector.n}`);
    assert.equal(result.upperSum, vector.upperSum, `upperSum mismatch for ${vector.meanText} n=${vector.n}`);
    if (!vector.possible) {
      assert.equal(result.nearestMean, vector.nearestMean, `nearestMean mismatch for ${vector.meanText} n=${vector.n}`);
    }
  }
});

test("preserves trailing zeros, handles multi-item scales, and flags granularity limits", () => {
  const zeroPadded = evaluateGrimRow({ meanText: "3.10", nText: "20" });
  assert.equal(zeroPadded.status, "possible");
  assert.equal(zeroPadded.scale, 2);
  assert.equal(zeroPadded.normalizedMean, "3.10");

  const multiItem = evaluateGrimRow({ meanText: "3.13", nText: "20", itemsText: "5" });
  assert.equal(multiItem.status, "possible");
  assert.equal(multiItem.effectiveN, "100");

  const beyond = evaluateGrimRow({ meanText: "3.13", nText: "105" });
  assert.equal(beyond.status, "beyond_granularity");
  assert.equal(beyond.granularLimit, "100");
});

const MAX_DECIMAL_SCALE = 12;
const MAX_EXPONENT_ABS = 24;
const NEAREST_WINDOW_UNITS = 5n;

function pyFloorDiv(numerator, denominator) {
  const quotient = numerator / denominator;
  return numerator < 0n && numerator % denominator !== 0n ? quotient - 1n : quotient;
}

function absBigInt(value) {
  return value < 0n ? -value : value;
}

function pow10(exponent) {
  return 10n ** BigInt(exponent);
}

function formatScaledBigInt(scaledInt, scale, negativeZero = false) {
  const sign = scaledInt < 0n || (scaledInt === 0n && negativeZero) ? "-" : "";
  const digits = absBigInt(scaledInt).toString();
  if (scale === 0) return `${sign}${digits}`;
  const padded = digits.padStart(scale + 1, "0");
  const split = padded.length - scale;
  return `${sign}${padded.slice(0, split)}.${padded.slice(split)}`;
}

function parseExactDecimalMean(raw) {
  const trimmed = String(raw ?? "").trim();
  if (!trimmed) return { ok: false, errorCode: "empty_mean" };
  const match = trimmed.match(/^([+-])?(?:(\d+)(?:\.(\d*))?|\.(\d+))(?:[eE]([+-]?\d+))?$/);
  if (!match) return { ok: false, errorCode: "invalid_mean" };

  const [, signSymbol, intPart = "", fracPartA = "", fracPartB = "", expPart] = match;
  const fracPart = fracPartA || fracPartB;
  const digitsText = `${intPart}${fracPart}`;

  let expShift = 0;
  if (expPart !== undefined) {
    expShift = Number.parseInt(expPart, 10);
    if (!Number.isSafeInteger(expShift) || Math.abs(expShift) > MAX_EXPONENT_ABS) {
      return { ok: false, errorCode: "overflow_scale" };
    }
  }

  const rawExp = expShift - fracPart.length;
  const scale = rawExp < 0 ? -rawExp : 0;
  if (scale > MAX_DECIMAL_SCALE) {
    return { ok: false, errorCode: "excessive_precision" };
  }

  const magnitude = rawExp >= 0 ? BigInt(digitsText) * pow10(rawExp) : BigInt(digitsText);
  const scaledInt = signSymbol === "-" && magnitude > 0n ? -magnitude : magnitude;
  return {
    ok: true,
    scaledInt,
    scale,
    normalizedMean: formatScaledBigInt(scaledInt, scale),
  };
}

function parsePositiveIntegerBigInt(raw) {
  const trimmed = String(raw ?? "").trim();
  if (!/^[+]?\d+$/.test(trimmed)) return null;
  const parsed = BigInt(trimmed);
  return parsed > 0n ? parsed : null;
}

function grimSumInterval(scaledInt, scale, effectiveN) {
  const modulus = 2n * pow10(scale);
  const a = effectiveN * (2n * scaledInt - 1n);
  const b = effectiveN * (2n * scaledInt + 1n);
  const lower = scaledInt > 0n ? -pyFloorDiv(-a, modulus) : pyFloorDiv(a, modulus) + 1n;
  const upper = scaledInt < 0n ? pyFloorDiv(b, modulus) : -pyFloorDiv(-b, modulus) - 1n;
  return { lower, upper };
}

function nearestGrimMean(scaledInt, scale, effectiveN) {
  const scalePow = pow10(scale);
  const lower = pyFloorDiv((scaledInt - NEAREST_WINDOW_UNITS) * effectiveN, scalePow);
  const upper = -pyFloorDiv(-((scaledInt + NEAREST_WINDOW_UNITS) * effectiveN), scalePow);

  let bestScaled = null;
  let bestDiff = null;
  let bestNegativeZero = false;

  for (let total = lower; total <= upper; total += 1n) {
    const absTotal = absBigInt(total);
    const absRounded = (2n * absTotal * scalePow + effectiveN) / (2n * effectiveN);
    const signedRounded = total < 0n ? -absRounded : absRounded;
    const diff = absBigInt(signedRounded - scaledInt);
    if (bestDiff === null || diff < bestDiff) {
      bestDiff = diff;
      bestScaled = signedRounded;
      bestNegativeZero = total < 0n && absRounded === 0n;
    }
  }

  return bestScaled === null
    ? "not found"
    : formatScaledBigInt(bestScaled, scale, bestNegativeZero);
}

/**
 * Evaluates whether a reported decimal mean string can arise from dividing
 * an integer numerator by (n * items) under HALF_UP rounding, using pure BigInt.
 */
export function evaluateGrimRow({ label = "", meanText, nText, itemsText = "1" }) {
  const cleanLabel = String(label ?? "").trim();
  const rawMean = String(meanText ?? "");
  const rawN = String(nText ?? "");
  const cleanItems = String(itemsText ?? "").trim() || "1";

  const parsedMean = parseExactDecimalMean(rawMean);
  if (!parsedMean.ok) {
    return {
      status: "invalid",
      possible: null,
      label: cleanLabel,
      meanText: rawMean,
      normalizedMean: null,
      scale: null,
      nText: rawN,
      itemsText: cleanItems,
      n: null,
      items: null,
      effectiveN: null,
      lowerSum: null,
      upperSum: null,
      nearestMean: null,
      granularLimit: null,
      errorCode: parsedMean.errorCode,
    };
  }

  const n = parsePositiveIntegerBigInt(rawN);
  if (n === null) {
    return {
      status: "invalid",
      possible: null,
      label: cleanLabel,
      meanText: rawMean,
      normalizedMean: parsedMean.normalizedMean,
      scale: parsedMean.scale,
      nText: rawN,
      itemsText: cleanItems,
      n: null,
      items: null,
      effectiveN: null,
      lowerSum: null,
      upperSum: null,
      nearestMean: null,
      granularLimit: null,
      errorCode: "invalid_n",
    };
  }

  const items = parsePositiveIntegerBigInt(cleanItems);
  if (items === null) {
    return {
      status: "invalid",
      possible: null,
      label: cleanLabel,
      meanText: rawMean,
      normalizedMean: parsedMean.normalizedMean,
      scale: parsedMean.scale,
      nText: rawN,
      itemsText: cleanItems,
      n: n.toString(),
      items: null,
      effectiveN: null,
      lowerSum: null,
      upperSum: null,
      nearestMean: null,
      granularLimit: null,
      errorCode: "invalid_items",
    };
  }

  const effectiveN = n * items;
  const { scaledInt, scale, normalizedMean } = parsedMean;
  const { lower, upper } = grimSumInterval(scaledInt, scale, effectiveN);
  const possible = lower <= upper;
  const granularLimit = pow10(scale);
  const nearestMean = possible ? normalizedMean : nearestGrimMean(scaledInt, scale, effectiveN);
  const status = !possible
    ? "impossible"
    : effectiveN > granularLimit
      ? "beyond_granularity"
      : "possible";

  return {
    status,
    possible,
    label: cleanLabel,
    meanText: rawMean.trim(),
    normalizedMean,
    scale,
    nText: rawN.trim(),
    itemsText: cleanItems,
    n: n.toString(),
    items: items.toString(),
    effectiveN: effectiveN.toString(),
    lowerSum: lower.toString(),
    upperSum: upper.toString(),
    nearestMean,
    granularLimit: granularLimit.toString(),
  };
}

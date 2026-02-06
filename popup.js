function clamp(x, lo, hi) {
    return Math.max(lo, Math.min(hi, x));
}

function fmtMoney(x) {
    return `$${x.toFixed(2)}`;
}

// Total = (bid*(1+feePct) + feeFixed) * (1+taxRate)
function totalFromBid(bid, feeFixed, feePct, taxRate) {
    const subtotal = bid * (1 + feePct) + feeFixed;
    const total = subtotal * (1 + taxRate);
    return { subtotal, total };
}

// Solve for max bid given cap percent of retail
function maxBidFromCap(retail, capPct, feeFixed, feePct, taxRate) {
    const capTotal = (capPct / 100) * retail;
    const raw = (capTotal / (1 + taxRate) - feeFixed) / (1 + feePct);
    return Math.max(0, raw);
}

function readNum(id) {
    const v = Number(document.getElementById(id).value);
    return Number.isFinite(v) ? v : null;
}

function setValue(id, v) {
    document.getElementById(id).value = v;
}

let syncing = false;

function recompute() {
    const retail = readNum("retail");
    const feeFixed = readNum("feeFixed");
    const feePct = readNum("feePct");
    const taxRate = readNum("taxRate");
    const capPct = readNum("capPct");
    const bidStr = document.getElementById("bid").value.trim();
    const bid = bidStr === "" ? null : Number(bidStr);

    const headline = document.getElementById("headline");
    const details = document.getElementById("details");
    const range = document.getElementById("range");

    if ([retail, feeFixed, feePct, taxRate, capPct].some(v => v === null)) {
        headline.textContent = "Enter valid numbers.";
        details.textContent = "";
        range.textContent = "";
        return;
    }
    if (retail < 0 || feeFixed < 0 || feePct < 0 || taxRate < 0) {
        headline.textContent = "Values must be non-negative.";
        details.textContent = "";
        range.textContent = "";
        return;
    }

    const capPctClamped = clamp(capPct, 0, 100);
    if (capPctClamped !== capPct && !syncing) {
        syncing = true;
        setValue("capPct", capPctClamped);
        setValue("capSlider", capPctClamped);
        syncing = false;
    }

    const maxBid = maxBidFromCap(retail, capPctClamped, feeFixed, feePct, taxRate);
    const maxCosts = totalFromBid(maxBid, feeFixed, feePct, taxRate);
    const capTotal = (capPctClamped / 100) * retail;

    headline.textContent = `Max bid at ${Math.round(capPctClamped)}% cap: ${fmtMoney(maxBid)}`;
    let text =
        `Max-bid subtotal (bid + fees): ${fmtMoney(maxCosts.subtotal)}\n` +
        `Max-bid total (after tax): ${fmtMoney(maxCosts.total)}\n` +
        `Cap total: ${fmtMoney(capTotal)}`;

    if (bid !== null && Number.isFinite(bid)) {
        const b = Math.max(0, bid);
        const costs = totalFromBid(b, feeFixed, feePct, taxRate);
        if (retail > 0) {
            const impliedPct = (costs.total / retail) * 100;
            text +=
                `\n\nYour bid: ${fmtMoney(b)}\n` +
                `Your subtotal (bid + fees): ${fmtMoney(costs.subtotal)}\n` +
                `Your total (after tax): ${fmtMoney(costs.total)}\n` +
                `Implied cap: ${impliedPct.toFixed(1)}% of retail`;
        } else {
            text += `\n\nRetail must be > 0 to compute implied percent.`;
        }
    }

    details.textContent = text;

    const bid20 = maxBidFromCap(retail, 20, feeFixed, feePct, taxRate);
    const bid30 = maxBidFromCap(retail, 30, feeFixed, feePct, taxRate);
    range.textContent = `20% to 30% cap bid range: ${fmtMoney(bid20)} to ${fmtMoney(bid30)}`;
}

function hookInputs() {
    const ids = ["retail", "feeFixed", "feePct", "taxRate", "capPct", "bid"];
    ids.forEach(id => {
        document.getElementById(id).addEventListener("input", recompute);
    });

    document.getElementById("capSlider").addEventListener("input", (e) => {
        if (syncing) return;
        syncing = true;
        setValue("capPct", e.target.value);
        syncing = false;
        recompute();
    });

    document.getElementById("capPct").addEventListener("input", (e) => {
        const v = Number(e.target.value);
        if (!Number.isFinite(v)) return;
        const c = clamp(v, 0, 100);
        if (syncing) return;
        syncing = true;
        setValue("capSlider", c);
        syncing = false;
        recompute();
    });

    document.getElementById("copyMaxBid").addEventListener("click", async () => {
        const retail = readNum("retail");
        const feeFixed = readNum("feeFixed");
        const feePct = readNum("feePct");
        const taxRate = readNum("taxRate");
        const capPct = readNum("capPct");
        if ([retail, feeFixed, feePct, taxRate, capPct].some(v => v === null)) return;

        const maxBid = maxBidFromCap(retail, clamp(capPct, 0, 100), feeFixed, feePct, taxRate);
        await navigator.clipboard.writeText(maxBid.toFixed(2));
    });
}

hookInputs();
recompute();
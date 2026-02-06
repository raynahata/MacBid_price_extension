# import tkinter as tk
# from tkinter import ttk, messagebox

# def safe_float(s: str):
#     try:
#         return float(s)
#     except Exception:
#         return None

# def clamp(x: float, lo: float, hi: float) -> float:
#     return max(lo, min(hi, x))

# def compute_max_bid(retail, pct_cap, fee_fixed, fee_pct, tax_rate):
#     """
#     Computes maximum bid such that:
#       (bid*(1+fee_pct) + fee_fixed) * (1+tax_rate) <= pct_cap * retail
#     Returns bid_max (>= 0).
#     """
#     cap_total = pct_cap * retail
#     denom_tax = (1.0 + tax_rate)
#     denom_fee = (1.0 + fee_pct)

#     raw = (cap_total / denom_tax - fee_fixed) / denom_fee
#     return max(0.0, raw)

# def total_cost_from_bid(bid, fee_fixed, fee_pct, tax_rate):
#     subtotal = bid * (1.0 + fee_pct) + fee_fixed
#     total = subtotal * (1.0 + tax_rate)
#     return subtotal, total

# def fmt_money(x):
#     return f"${x:,.2f}"

# def recompute(*_):
#     retail = safe_float(retail_var.get())
#     fee_fixed = safe_float(fee_fixed_var.get())
#     fee_pct = safe_float(fee_pct_var.get())
#     tax_rate = safe_float(tax_rate_var.get())

#     if retail is None or fee_fixed is None or fee_pct is None or tax_rate is None:
#         result_var.set("Enter valid numbers.")
#         range_var.set("")
#         details_var.set("")
#         return

#     if retail < 0 or fee_fixed < 0 or fee_pct < 0 or tax_rate < 0:
#         result_var.set("Values must be non-negative.")
#         range_var.set("")
#         details_var.set("")
#         return

#     pct_val = safe_float(pct_entry_var.get())
#     if pct_val is None:
#         result_var.set("Enter a valid percent (0 to 100).")
#         range_var.set("")
#         details_var.set("")
#         return

#     pct_val = clamp(pct_val, 0.0, 100.0)

#     pct = pct_val / 100.0
#     bid_max = compute_max_bid(retail, pct, fee_fixed, fee_pct, tax_rate)
#     subtotal, total = total_cost_from_bid(bid_max, fee_fixed, fee_pct, tax_rate)

#     result_var.set(f"Max bid at {pct_val:.0f}% cap: {fmt_money(bid_max)}")
#     details_var.set(
#         f"Estimated subtotal (bid + fees): {fmt_money(subtotal)}\n"
#         f"Estimated total (after tax): {fmt_money(total)}\n"
#         f"Cap total: {fmt_money(pct * retail)}"
#     )

#     bid_20 = compute_max_bid(retail, 0.20, fee_fixed, fee_pct, tax_rate)
#     bid_30 = compute_max_bid(retail, 0.30, fee_fixed, fee_pct, tax_rate)
#     range_var.set(f"Bid range for 20% to 30% caps: {fmt_money(bid_20)} to {fmt_money(bid_30)}")

# def sync_from_slider(_=None):
#     # Slider drives the entry
#     val = pct_slider.get()
#     pct_entry_var.set(f"{val:.0f}")
#     recompute()

# def sync_from_entry(*_):
#     # Entry drives the slider (with clamping)
#     val = safe_float(pct_entry_var.get())
#     if val is None:
#         return
#     val = clamp(val, 0.0, 100.0)
#     # avoid re-entrant loop by setting only if different enough
#     if abs(pct_slider.get() - val) > 0.5:
#         pct_slider.set(val)
#     recompute()

# def copy_max_bid():
#     retail = safe_float(retail_var.get())
#     fee_fixed = safe_float(fee_fixed_var.get())
#     fee_pct = safe_float(fee_pct_var.get())
#     tax_rate = safe_float(tax_rate_var.get())
#     pct_val = safe_float(pct_entry_var.get())

#     if retail is None or fee_fixed is None or fee_pct is None or tax_rate is None or pct_val is None:
#         messagebox.showerror("Error", "Please enter valid numbers first.")
#         return

#     pct_val = clamp(pct_val, 0.0, 100.0)
#     bid_max = compute_max_bid(retail, pct_val / 100.0, fee_fixed, fee_pct, tax_rate)

#     root.clipboard_clear()
#     root.clipboard_append(f"{bid_max:.2f}")
#     messagebox.showinfo("Copied", f"Copied max bid: {bid_max:.2f}")

# root = tk.Tk()
# root.title("Mac.Bid Max Bid Calculator")

# main = ttk.Frame(root, padding=12)
# main.grid(row=0, column=0, sticky="nsew")

# root.columnconfigure(0, weight=1)
# root.rowconfigure(0, weight=1)
# main.columnconfigure(1, weight=1)

# # Inputs
# retail_var = tk.StringVar(value="100")
# fee_fixed_var = tk.StringVar(value="3")
# fee_pct_var = tk.StringVar(value="0.15")
# tax_rate_var = tk.StringVar(value="0.06")

# ttk.Label(main, text="Retail price ($):").grid(row=0, column=0, sticky="w", pady=3)
# ttk.Entry(main, textvariable=retail_var).grid(row=0, column=1, sticky="ew", pady=3)

# ttk.Label(main, text="Fixed fee ($):").grid(row=1, column=0, sticky="w", pady=3)
# ttk.Entry(main, textvariable=fee_fixed_var).grid(row=1, column=1, sticky="ew", pady=3)

# ttk.Label(main, text="Fee rate (fraction):").grid(row=2, column=0, sticky="w", pady=3)
# ttk.Entry(main, textvariable=fee_pct_var).grid(row=2, column=1, sticky="ew", pady=3)

# ttk.Label(main, text="Sales tax rate (fraction):").grid(row=3, column=0, sticky="w", pady=3)
# ttk.Entry(main, textvariable=tax_rate_var).grid(row=3, column=1, sticky="ew", pady=3)

# # Cap % with slider + manual entry
# ttk.Label(main, text="Cap percent of retail:").grid(row=4, column=0, sticky="w", pady=(10, 3))

# cap_row = ttk.Frame(main)
# cap_row.grid(row=4, column=1, sticky="ew", pady=(10, 3))
# cap_row.columnconfigure(0, weight=1)

# pct_slider = ttk.Scale(cap_row, from_=0, to=100, orient="horizontal", command=sync_from_slider)
# pct_slider.grid(row=0, column=0, sticky="ew")

# pct_entry_var = tk.StringVar(value="30")
# pct_entry = ttk.Entry(cap_row, textvariable=pct_entry_var, width=6)
# pct_entry.grid(row=0, column=1, sticky="e", padx=(8, 0))

# pct_value_label = ttk.Label(main, text="30%")
# pct_value_label.grid(row=5, column=1, sticky="w")

# def update_pct_label(*_):
#     val = safe_float(pct_entry_var.get())
#     if val is None:
#         pct_value_label.config(text="(enter 0-100)")
#     else:
#         pct_value_label.config(text=f"{clamp(val, 0.0, 100.0):.0f}%")

# # Outputs
# result_var = tk.StringVar(value="")
# range_var = tk.StringVar(value="")
# details_var = tk.StringVar(value="")

# ttk.Separator(main).grid(row=6, column=0, columnspan=2, sticky="ew", pady=10)

# ttk.Label(main, textvariable=result_var, font=("TkDefaultFont", 12, "bold")).grid(
#     row=7, column=0, columnspan=2, sticky="w", pady=4
# )
# ttk.Label(main, textvariable=range_var).grid(row=8, column=0, columnspan=2, sticky="w", pady=2)

# ttk.Label(main, textvariable=details_var, justify="left").grid(
#     row=9, column=0, columnspan=2, sticky="w", pady=6
# )

# btns = ttk.Frame(main)
# btns.grid(row=10, column=0, columnspan=2, sticky="ew", pady=(8, 0))
# btns.columnconfigure(0, weight=1)
# btns.columnconfigure(1, weight=1)

# ttk.Button(btns, text="Recompute", command=recompute).grid(row=0, column=0, sticky="ew", padx=(0, 6))
# ttk.Button(btns, text="Copy Max Bid", command=copy_max_bid).grid(row=0, column=1, sticky="ew", padx=(6, 0))

# # Recompute when entries change
# for var in (retail_var, fee_fixed_var, fee_pct_var, tax_rate_var):
#     var.trace_add("write", recompute)

# # Keep slider + entry in sync
# pct_entry_var.trace_add("write", lambda *_: (update_pct_label(), sync_from_entry()))
# pct_slider.set(30)

# update_pct_label()
# recompute()
# root.mainloop()
import tkinter as tk
from tkinter import ttk, messagebox

def safe_float(s: str):
    try:
        return float(s)
    except Exception:
        return None

def clamp(x: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, x))

def compute_max_bid(retail, pct_cap, fee_fixed, fee_pct, tax_rate):
    """
    Max bid such that:
      (bid*(1+fee_pct) + fee_fixed) * (1+tax_rate) <= pct_cap * retail
    """
    cap_total = pct_cap * retail
    raw = (cap_total / (1.0 + tax_rate) - fee_fixed) / (1.0 + fee_pct)
    return max(0.0, raw)

def total_cost_from_bid(bid, fee_fixed, fee_pct, tax_rate):
    subtotal = bid * (1.0 + fee_pct) + fee_fixed
    total = subtotal * (1.0 + tax_rate)
    return subtotal, total

def fmt_money(x):
    return f"${x:,.2f}"

# Prevents entry/slider/programmatic updates from triggering each other recursively
_syncing = False

def recompute(*_):
    retail = safe_float(retail_var.get())
    fee_fixed = safe_float(fee_fixed_var.get())
    fee_pct = safe_float(fee_pct_var.get())
    tax_rate = safe_float(tax_rate_var.get())
    bid_in = safe_float(bid_entry_var.get()) if bid_entry_var.get().strip() != "" else None

    if retail is None or fee_fixed is None or fee_pct is None or tax_rate is None:
        result_var.set("Enter valid numbers.")
        range_var.set("")
        details_var.set("")
        return

    if retail < 0 or fee_fixed < 0 or fee_pct < 0 or tax_rate < 0:
        result_var.set("Values must be non-negative.")
        range_var.set("")
        details_var.set("")
        return

    # Always compute the cap-driven max bid
    pct_val = safe_float(pct_entry_var.get())
    if pct_val is None:
        result_var.set("Enter a valid percent (0 to 100).")
        range_var.set("")
        details_var.set("")
        return

    pct_val = clamp(pct_val, 0.0, 100.0)
    pct = pct_val / 100.0

    bid_max = compute_max_bid(retail, pct, fee_fixed, fee_pct, tax_rate)
    subtotal_max, total_max = total_cost_from_bid(bid_max, fee_fixed, fee_pct, tax_rate)

    # If user typed a bid, also compute reverse direction (what % cap that bid implies)
    reverse_line = ""
    if bid_in is not None:
        bid_in = max(0.0, bid_in)
        subtotal_in, total_in = total_cost_from_bid(bid_in, fee_fixed, fee_pct, tax_rate)

        if retail > 0:
            implied_pct = (total_in / retail) * 100.0
            reverse_line = (
                f"\n\nYour bid: {fmt_money(bid_in)}\n"
                f"Your subtotal (bid + fees): {fmt_money(subtotal_in)}\n"
                f"Your total (after tax): {fmt_money(total_in)}\n"
                f"Implied cap: {implied_pct:.1f}% of retail"
            )
        else:
            reverse_line = "\n\nRetail must be > 0 to compute implied percent."

    result_var.set(f"Max bid at {pct_val:.0f}% cap: {fmt_money(bid_max)}")
    details_var.set(
        f"Max-bid subtotal (bid + fees): {fmt_money(subtotal_max)}\n"
        f"Max-bid total (after tax): {fmt_money(total_max)}\n"
        f"Cap total: {fmt_money(pct * retail)}"
        f"{reverse_line}"
    )

    bid_20 = compute_max_bid(retail, 0.20, fee_fixed, fee_pct, tax_rate)
    bid_30 = compute_max_bid(retail, 0.30, fee_fixed, fee_pct, tax_rate)
    range_var.set(f"Bid range for 20% to 30% caps: {fmt_money(bid_20)} to {fmt_money(bid_30)}")

def sync_from_slider(_=None):
    global _syncing
    if _syncing:
        return
    _syncing = True
    val = pct_slider.get()
    pct_entry_var.set(f"{val:.0f}")
    _syncing = False
    recompute()

def sync_from_entry(*_):
    global _syncing
    if _syncing:
        return
    val = safe_float(pct_entry_var.get())
    if val is None:
        update_pct_label()
        return
    val = clamp(val, 0.0, 100.0)
    _syncing = True
    # avoid jitter while typing, but keep it close
    if abs(pct_slider.get() - val) > 0.5:
        pct_slider.set(val)
    _syncing = False
    update_pct_label()
    recompute()

def copy_max_bid():
    retail = safe_float(retail_var.get())
    fee_fixed = safe_float(fee_fixed_var.get())
    fee_pct = safe_float(fee_pct_var.get())
    tax_rate = safe_float(tax_rate_var.get())
    pct_val = safe_float(pct_entry_var.get())

    if retail is None or fee_fixed is None or fee_pct is None or tax_rate is None or pct_val is None:
        messagebox.showerror("Error", "Please enter valid numbers first.")
        return

    pct_val = clamp(pct_val, 0.0, 100.0)
    bid_max = compute_max_bid(retail, pct_val / 100.0, fee_fixed, fee_pct, tax_rate)

    root.clipboard_clear()
    root.clipboard_append(f"{bid_max:.2f}")
    messagebox.showinfo("Copied", f"Copied max bid: {bid_max:.2f}")

root = tk.Tk()
root.title("Mac.Bid Max Bid Calculator")

main = ttk.Frame(root, padding=12)
main.grid(row=0, column=0, sticky="nsew")

root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)
main.columnconfigure(1, weight=1)

# Inputs
retail_var = tk.StringVar(value="100")
fee_fixed_var = tk.StringVar(value="3")
fee_pct_var = tk.StringVar(value="0.15")
tax_rate_var = tk.StringVar(value="0.06")

ttk.Label(main, text="Retail price ($):").grid(row=0, column=0, sticky="w", pady=3)
ttk.Entry(main, textvariable=retail_var).grid(row=0, column=1, sticky="ew", pady=3)

ttk.Label(main, text="Fixed fee ($):").grid(row=1, column=0, sticky="w", pady=3)
ttk.Entry(main, textvariable=fee_fixed_var).grid(row=1, column=1, sticky="ew", pady=3)

ttk.Label(main, text="Fee rate (fraction):").grid(row=2, column=0, sticky="w", pady=3)
ttk.Entry(main, textvariable=fee_pct_var).grid(row=2, column=1, sticky="ew", pady=3)

ttk.Label(main, text="Sales tax rate (fraction):").grid(row=3, column=0, sticky="w", pady=3)
ttk.Entry(main, textvariable=tax_rate_var).grid(row=3, column=1, sticky="ew", pady=3)

# Cap % with slider + manual entry
ttk.Label(main, text="Cap percent of retail (%):").grid(row=4, column=0, sticky="w", pady=(10, 3))

cap_row = ttk.Frame(main)
cap_row.grid(row=4, column=1, sticky="ew", pady=(10, 3))
cap_row.columnconfigure(0, weight=1)

pct_slider = ttk.Scale(cap_row, from_=0, to=100, orient="horizontal", command=sync_from_slider)
pct_slider.grid(row=0, column=0, sticky="ew")

pct_entry_var = tk.StringVar(value="30")
pct_entry = ttk.Entry(cap_row, textvariable=pct_entry_var, width=6)
pct_entry.grid(row=0, column=1, sticky="e", padx=(8, 0))

pct_value_label = ttk.Label(main, text="30%")
pct_value_label.grid(row=5, column=1, sticky="w")

def update_pct_label(*_):
    val = safe_float(pct_entry_var.get())
    if val is None:
        pct_value_label.config(text="(enter 0-100)")
    else:
        pct_value_label.config(text=f"{clamp(val, 0.0, 100.0):.0f}%")

# NEW: Bid input for reverse direction
ttk.Label(main, text="Bid you plan to place ($):").grid(row=6, column=0, sticky="w", pady=3)
bid_entry_var = tk.StringVar(value="")
ttk.Entry(main, textvariable=bid_entry_var).grid(row=6, column=1, sticky="ew", pady=3)

# Outputs
result_var = tk.StringVar(value="")
range_var = tk.StringVar(value="")
details_var = tk.StringVar(value="")

ttk.Separator(main).grid(row=7, column=0, columnspan=2, sticky="ew", pady=10)

ttk.Label(main, textvariable=result_var, font=("TkDefaultFont", 12, "bold")).grid(
    row=8, column=0, columnspan=2, sticky="w", pady=4
)
ttk.Label(main, textvariable=range_var).grid(row=9, column=0, columnspan=2, sticky="w", pady=2)

ttk.Label(main, textvariable=details_var, justify="left").grid(
    row=10, column=0, columnspan=2, sticky="w", pady=6
)

btns = ttk.Frame(main)
btns.grid(row=11, column=0, columnspan=2, sticky="ew", pady=(8, 0))
btns.columnconfigure(0, weight=1)
btns.columnconfigure(1, weight=1)

ttk.Button(btns, text="Recompute", command=recompute).grid(row=0, column=0, sticky="ew", padx=(0, 6))
ttk.Button(btns, text="Copy Max Bid", command=copy_max_bid).grid(row=0, column=1, sticky="ew", padx=(6, 0))

# Recompute when entries change
for var in (retail_var, fee_fixed_var, fee_pct_var, tax_rate_var, bid_entry_var):
    var.trace_add("write", recompute)

# Keep slider + entry in sync
pct_entry_var.trace_add("write", sync_from_entry)

pct_slider.set(30)
update_pct_label()
recompute()
root.mainloop()
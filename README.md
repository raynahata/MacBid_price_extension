# MacBid Max Bid Calculator Chrome Extension

---

## How to install the extension in Chrome

1. Open Chrome and go to:  
   `chrome://extensions`

2. Turn on **Developer mode** in the top right corner.

3. Click **Load unpacked**.

4. Select the entire extension folder containing these files.

5. You will now see the extension icon in your toolbar. Click it to open the calculator.

---

This Chrome extension helps you decide how much to bid on MacBid by automatically accounting for:

- A fixed MacBid fee (default $3)  
- A 15% buyer premium  
- Pennsylvania sales tax (default 6%)  

The calculator works in **two directions**:

1. **Percent to Bid**  
   You enter a cap percentage of retail (for example 20% to 30%), and the tool tells you the **maximum bid** you can place so that your total after fees and tax stays within that cap.

2. **Bid to Percent (reverse mode)**  
   You can type in a bid you are considering, and the tool shows you **what percentage of retail that bid really represents after fees and tax.**

---

## Files in this folder

- `manifest.json`  
  Defines this as a Chrome extension and sets up the popup.

- `popup.html`  
  The user interface that appears when you click the extension icon.

- `popup.css`  
  Styles the popup so it looks clean and readable.

- `popup.js`  
  Contains all of the math and logic for calculating bids and percentages.



## How the math works

The total you pay is calculated as: Total = (1.15 × bid + 3) × 1.06

Where:

- 1.15 represents the 15% MacBid buyer premium  
- 3 is the fixed MacBid fee  
- 1.06 represents 6% Pennsylvania sales tax  

When you set a percentage cap, the calculator algebraically inverts this formula so you do not have to do the math yourself.

---

## Changing default fees or tax

If MacBid changes its fees, or if you are in a different state, you can edit the defaults in `popup.html`.

Look for these lines and adjust the values:

```html
<input id="feeFixed" value="3" />
<input id="feePct" value="0.15" />
<input id="taxRate" value="0.06" />
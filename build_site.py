"""Builds the VENDIGO / VELOX static website (Razorpay website approval pages).

Edit the SETTINGS below, then run:  python3 build_site.py
Output: the .html files next to this script (upload the whole folder).
"""
from pathlib import Path
from html import escape

# ---------------- SETTINGS (edit these) ----------------
COMPANY = "VELOX Innovations"
LEGAL_NAME = "VELOX Innovations"   # TODO: exact registered legal entity name (e.g. ... Private Limited)
PRODUCT = "VENDIGO"
EMAIL = "info@veloxinnos.com"
PHONE = "+91 95395 46642"
ADDRESS = "Kerala, India"          # TODO: full registered address
WEBSITE = "https://veloxinnos.com"
LAST_UPDATED = "10 December 2026"
REFUND_DAYS = "5-7 working days"
# --------------------------------------------------------

OUT = Path(__file__).parent

PAGES = [
    ("index.html", "Home"),
    ("about.html", "About us"),
    ("pricing.html", "Pricing"),
    ("checkout.html", "Buy / Checkout"),
    ("contact.html", "Contact us"),
    ("terms.html", "Terms & conditions"),
    ("privacy.html", "Privacy policy"),
    ("refund.html", "Refund & cancellation"),
    ("shipping.html", "Shipping & delivery"),
]

CSS = """
*{box-sizing:border-box}
body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:#1d2433;background:#f6f7f9;line-height:1.6}
a{color:#0b5cad}
header{background:#fff;border-bottom:1px solid #e3e6ea}
.bar{max-width:980px;margin:0 auto;padding:12px 20px;display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:12px;text-decoration:none;color:#1d2433}
.brand img{height:40px;width:auto}
.brand span{font-weight:700;letter-spacing:.06em;border-left:1px solid #d5d9df;padding-left:12px}
nav{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:.95rem}
nav a{text-decoration:none;color:#3b4456;padding:4px 0}
nav a.on{color:#0b5cad;font-weight:600;border-bottom:2px solid #0b5cad}
main{max-width:980px;margin:0 auto;padding:28px 20px 40px}
.card{background:#fff;border:1px solid #e3e6ea;border-radius:10px;padding:24px 28px;margin-bottom:20px}
h1{font-size:1.8rem;margin:0 0 6px;line-height:1.25}
h2{font-size:1.2rem;margin:26px 0 8px}
.muted{color:#5c6678;font-size:.92rem}
.hero{background:#10233f;color:#fff;border:0}
.hero h1{font-size:2rem}
.hero p{color:#d5deeb;max-width:640px}
.btn{display:inline-block;background:#f4b400;color:#10233f;font-weight:700;text-decoration:none;padding:10px 18px;border-radius:6px;margin-top:8px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}
.grid .card{margin:0}
.grid h3{margin:0 0 6px;font-size:1.05rem}
table{width:100%;border-collapse:collapse;margin:10px 0}
th,td{text-align:left;padding:10px 12px;border-bottom:1px solid #e3e6ea}
th{background:#f0f3f7}
td.r,th.r{text-align:right}
footer{background:#fff;border-top:1px solid #e3e6ea;font-size:.88rem;color:#5c6678}
footer .bar{display:block}
footer nav{margin:6px 0}
@media (max-width:600px){.card{padding:18px}h1{font-size:1.5rem}.hero h1{font-size:1.6rem}}
"""


def page(fname, title, body):
    nav = "".join(
        f'<a href="{f}"{" class=on" if f == fname else ""}>{escape(t)}</a>'
        for f, t in PAGES
    )
    fnav = "".join(f'<a href="{f}">{escape(t)}</a>' for f, t in PAGES[1:])
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} | {PRODUCT} by {COMPANY}</title>
<meta name="description" content="{PRODUCT} sanitary napkin UPI vending machines by {COMPANY}, {ADDRESS}.">
<link rel="icon" href="assets/velox_logo.png">
<style>{CSS}</style>
</head>
<body>
<header><div class="bar">
<a class="brand" href="index.html"><img src="assets/velox_logo.png" alt="{COMPANY} logo"><span>{PRODUCT}</span></a>
<nav>{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer><div class="bar">
<nav>{fnav}</nav>
<div>&copy; 2026 {LEGAL_NAME}. {ADDRESS}. Email <a href="mailto:{EMAIL}">{EMAIL}</a> &middot; Phone <a href="tel:{PHONE.replace(' ', '')}">{PHONE}</a></div>
</div></footer>
</body>
</html>
"""
    (OUT / fname).write_text(html, encoding="utf-8")


def policy(title, inner):
    return f'<div class="card"><h1>{title}</h1><p class="muted">Last updated: {LAST_UPDATED}</p>{inner}</div>'


HOME = f"""
<div class="card hero">
<h1>{PRODUCT}: sanitary napkins by UPI, anytime</h1>
<p>{PRODUCT} is a smart sanitary napkin vending machine from {COMPANY}, installed in colleges, schools,
offices and hospitals. Pick a pack on the machine,
scan the UPI QR code with any UPI app (Google Pay, PhonePe, Paytm, BHIM and others), and the
machine dispenses your item as soon as the payment is confirmed. No cash, no coins, no change needed.</p>
<a class="btn" href="checkout.html">Buy now</a>
</div>
<div class="grid">
<div class="card"><h3>1. Choose</h3><p>Select a product on the machine. The price is shown before you pay.</p></div>
<div class="card"><h3>2. Scan &amp; pay</h3><p>Scan the QR code on the machine and pay the exact amount through UPI. Payments are processed securely by Razorpay.</p></div>
<div class="card"><h3>3. Collect</h3><p>The machine confirms the payment within seconds and dispenses your product.</p></div>
</div>
<div class="card" style="margin-top:20px">
<h2 style="margin-top:0">Payment problem?</h2>
<p>If money was debited but the product did not come out, it will be refunded to your UPI account
in {REFUND_DAYS}. See our <a href="refund.html">Refund &amp; cancellation policy</a> or
<a href="contact.html">contact us</a>.</p>
</div>
"""

ABOUT = f"""
<div class="card">
<h1>About us</h1>
<p><b>Legal entity name:</b> {LEGAL_NAME}<br><b>Brand / product:</b> {PRODUCT}<br><b>Registered address:</b> {ADDRESS}<br><b>Email:</b> <a href="mailto:{EMAIL}">{EMAIL}</a> &middot; <b>Mobile:</b> {PHONE}</p>
<p>{COMPANY} is an embedded systems and hardware design company based in {ADDRESS}.
We design electronics, firmware and connected devices for businesses and institutions.
Our main website is <a href="{WEBSITE}">{WEBSITE.replace('https://', '')}</a>.</p>
<h2>What is {PRODUCT}?</h2>
<p>{PRODUCT} is our UPI-enabled sanitary napkin vending machine. Each machine shows a UPI QR code.
When a customer pays, Razorpay confirms the payment to the machine, and the machine dispenses
the selected product automatically. {PRODUCT} machines are installed in places such as colleges,
schools, offices, hospitals and other institutions, so that women and girls can get sanitary napkins
privately, at any time, without cash.</p>
<h2>What we do</h2>
<ul>
<li>Design and build the controller hardware and firmware for {PRODUCT} machines.</li>
<li>Operate {PRODUCT} machines and sell sanitary napkins and other personal hygiene products through them using UPI payments.</li>
<li>Provide setup, maintenance and customer support for every machine.</li>
</ul>
<h2>Our promise</h2>
<p>Simple, cashless and reliable vending. If a payment goes through and the item is not delivered,
the customer always gets the money back.</p>
</div>
"""

PRODUCTS = [  # TODO: confirm names, pack sizes and prices
    ("A1", "Sanitary napkin, 1 pad", 5),
    ("A2", "Sanitary napkins, pack of 2", 10),
    ("A3", "Sanitary napkins, pack of 3", 15),
    ("A4", "Sanitary napkins, pack of 6", 30),
]
PRICE_ROWS = "".join(f'<tr><td>{sl}</td><td>{n}</td><td class="r">&#8377; {pr}</td></tr>' for sl, n, pr in PRODUCTS)

PRICING = f"""
<div class="card">
<h1>Pricing</h1><p><a class="btn" href="checkout.html">Buy a product</a></p>
<p>All prices are in Indian Rupees (INR) and include applicable taxes. The price of each product
is shown on the machine before payment, and the customer pays exactly that amount through UPI.
There are no extra charges, convenience fees or hidden costs for customers.</p>
<h2>Current product price list</h2>
<table>
<tr><th>Slot</th><th>Product</th><th class="r">Price (INR)</th></tr>
{PRICE_ROWS}
</table>
<p class="muted">Price range on {PRODUCT} machines: &#8377;5 to &#8377;50 per item. Product range and prices
may differ between machines and locations; the price displayed on the machine at the time of
purchase is final.</p>
<h2>For institutions</h2>
<p>Institutions that want a {PRODUCT} machine installed can contact us at
<a href="mailto:{EMAIL}">{EMAIL}</a> for a written quotation.</p>
</div>
"""

CONTACT = f"""
<div class="card">
<h1>Contact us</h1>
<p>We are happy to help with payments, refunds, machine problems or business enquiries.</p>
<table>
<tr><th style="width:34%">Legal entity name</th><td>{LEGAL_NAME}</td></tr>
<tr><th>Product</th><td>{PRODUCT} sanitary napkin UPI vending machines</td></tr>
<tr><th>Registered address</th><td>{ADDRESS}</td></tr>
<tr><th>Email</th><td><a href="mailto:{EMAIL}">{EMAIL}</a></td></tr>
<tr><th>Mobile</th><td><a href="tel:{PHONE.replace(' ', '')}">{PHONE}</a></td></tr>
<tr><th>Support hours</th><td>Monday to Saturday, 9:30 AM to 6:00 PM IST</td></tr>
</table>
<h2>Reporting a payment problem</h2>
<p>Please send us the date and time of the payment, the amount, the machine location (or machine ID
shown on the machine) and the UPI transaction ID from your payment app. We reply within 2 working days.</p>
</div>
"""

TERMS = policy("Terms &amp; conditions", f"""
<p>These terms apply to every purchase made on a {PRODUCT} vending machine operated by {COMPANY}
("we", "us"). By paying on a {PRODUCT} machine you agree to these terms.</p>
<h2>1. Service</h2>
<p>{PRODUCT} machines sell sanitary napkins and other personal hygiene products. You select a product, pay the displayed price by UPI
through the QR code on the machine, and the machine dispenses the product after the payment is confirmed.</p>
<h2>2. Prices and payment</h2>
<p>Prices are in INR and shown on the machine and on our <a href="pricing.html">Pricing</a> page.
Payments are processed by Razorpay Software Private Limited. We do not see or store your UPI PIN,
bank account or card details. Please pay the exact amount shown for the selected product.</p>
<h2>3. Delivery of products</h2>
<p>Products are handed over instantly by the machine at the time of purchase. Please collect your
product from the machine immediately. See <a href="shipping.html">Shipping &amp; delivery</a>.</p>
<h2>4. Failed vends and refunds</h2>
<p>If your payment succeeded but the product was not dispensed, you will get a full refund as described
in our <a href="refund.html">Refund &amp; cancellation policy</a>.</p>
<h2>5. Proper use</h2>
<p>Do not damage, tamper with or misuse the machine. Do not make payments to the machine QR code other
than for a product purchase.</p>
<h2>6. Liability</h2>
<p>Our liability for any purchase is limited to the amount you paid for that purchase. We are not
responsible for delays caused by your bank, UPI app, network outages or events outside our control,
but we will always refund a paid-but-not-delivered purchase.</p>
<h2>7. Changes</h2>
<p>We may update these terms. The version on this page on the date of your purchase applies.</p>
<h2>8. Governing law</h2>
<p>These terms are governed by the laws of India. Courts in Kerala, India have jurisdiction.</p>
<h2>9. Contact</h2>
<p>{COMPANY}, {ADDRESS}. Email <a href="mailto:{EMAIL}">{EMAIL}</a>, phone {PHONE}.</p>
""")

PRIVACY = policy("Privacy policy", f"""
<p>This policy explains what information {COMPANY} collects when you buy from a {PRODUCT} machine
or contact us, and how we use it.</p>
<h2>1. Information we collect</h2>
<ul>
<li><b>Payment details from Razorpay:</b> payment ID, amount, date and time, payment status and,
where provided by Razorpay, your UPI ID (VPA) or name as shown by your bank.</li>
<li><b>Machine data:</b> which machine and product slot the purchase was for, and whether the product was dispensed.</li>
<li><b>Contact information:</b> your name, email, phone number and message, if you contact us.</li>
</ul>
<p>We do <b>not</b> collect or store your UPI PIN, bank account number, card number or passwords.
Payments are handled by Razorpay under its own privacy policy.</p>
<h2>2. How we use it</h2>
<ul>
<li>To confirm your payment and dispense your product.</li>
<li>To process refunds and answer your questions.</li>
<li>To keep records required by law and to prevent fraud.</li>
<li>To monitor and improve the working of our machines.</li>
</ul>
<h2>3. Sharing</h2>
<p>We do not sell your information. We share it only with Razorpay and banks to process payments and
refunds, with our hosting provider that runs our servers, or when required by law.</p>
<h2>4. Storage and security</h2>
<p>Data is stored on secure cloud servers and protected by access controls and encrypted (HTTPS)
connections. Payment records are kept as long as needed for accounting and legal requirements.</p>
<h2>5. Cookies</h2>
<p>This website does not use tracking or advertising cookies.</p>
<h2>6. Your choices</h2>
<p>You can ask us to see or correct the personal information we hold about you by emailing
<a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>7. Changes</h2>
<p>We may update this policy and will post the new version on this page.</p>
""")

REFUND = policy("Refund &amp; cancellation policy", f"""
<h2>1. Paid but product not dispensed</h2>
<p>If your UPI payment was successful but the machine did not dispense your product (for example
because of a machine fault, empty slot, power or network problem), you will receive a
<b>full refund</b> of the amount paid. Refunds are made to the same UPI account / bank account used
for the payment, through Razorpay, within <b>{REFUND_DAYS}</b>.</p>
<h2>2. Wrong amount or payment without a selection</h2>
<p>If you paid an amount that does not match the selected product, paid without selecting a product,
or paid twice by mistake, the machine will not dispense, and the full amount will be refunded within
{REFUND_DAYS}.</p>
<h2>3. How to request a refund</h2>
<p>Every machine records failed vends, and we check these records and refund them, so in most cases you do not need to ask.
If you have not received your refund, email <a href="mailto:{EMAIL}">{EMAIL}</a> or call {PHONE}
with the date and time, amount, machine location and your UPI transaction ID.</p>
<h2>4. Cancellation</h2>
<p>Because products are dispensed instantly, a purchase cannot be cancelled after the product has been
dispensed. You can cancel before paying simply by not completing the payment. If you paid and the
product has not been dispensed, the purchase is treated as cancelled and refunded as above.</p>
<h2>5. Damaged or expired products</h2>
<p>If a product you received is damaged or past its expiry date, contact us within 24 hours of
purchase with a photo; we will refund the amount paid after checking.</p>
<h2>6. Refund time</h2>
<p>Once we start a refund, Razorpay sends it to your bank. Your bank may take up to {REFUND_DAYS}
to show it in your account.</p>
""")

SHIPPING = policy("Shipping &amp; delivery policy", f"""
<p>{PRODUCT} sells products only through its vending machines. We do not ship products by courier or post.</p>
<h2>Delivery</h2>
<p>The product is delivered instantly by the machine at the point of sale, usually within a few
seconds of the UPI payment being confirmed. There are no shipping or delivery charges.</p>
<h2>Delivery problems</h2>
<p>If the product is not dispensed after a successful payment, you will get a full refund as described in
our <a href="refund.html">Refund &amp; cancellation policy</a>.</p>
""")

cards = "".join(
    f'<div class="card"><h3>{n}</h3><p class="muted">Slot {sl}</p><p style="font-size:1.4rem;font-weight:700;margin:4px 0">&#8377; {pr}</p>'
    f'<button class="btn" style="border:0;cursor:pointer" onclick="buy(\'{sl}\',\'{n}\',{pr})">Buy now</button></div>'
    for sl, n, pr in PRODUCTS)
CHECKOUT = f"""
<div class="card"><h1>Buy / Checkout</h1>
<p>{PRODUCT} products are bought at the vending machine and paid with UPI through <b>Razorpay</b>.
Choose a product below to see the checkout steps and the order summary.</p></div>
<div class="grid">{cards}</div>
<div class="card" id="order" style="margin-top:20px;display:none">
<h2 style="margin-top:0">Order summary</h2>
<table><tr><th>Product</th><td id="o_name"></td></tr><tr><th>Slot</th><td id="o_slot"></td></tr>
<tr><th>Amount payable</th><td id="o_amt" style="font-weight:700"></td></tr>
<tr><th>Payment method</th><td>UPI (Google Pay, PhonePe, Paytm, BHIM, any UPI app) via Razorpay</td></tr></table>
<h2>Checkout steps</h2>
<ol>
<li><b>Select</b> the product on the machine keypad/screen. The machine shows the price.</li>
<li><b>Scan</b> the Razorpay UPI QR code shown on the machine with any UPI app.</li>
<li><b>Pay</b> the exact amount shown (<span id="o_amt2"></span>) and enter your UPI PIN in your own app.</li>
<li><b>Confirmation:</b> Razorpay confirms the payment to the machine within seconds; your UPI app shows the receipt.</li>
<li><b>Collect</b> your product from the machine.</li>
</ol>
<p class="muted">If the payment succeeds but the product is not dispensed, the full amount is refunded within {REFUND_DAYS}
(see <a href="refund.html">Refund &amp; cancellation</a>). By paying you agree to our <a href="terms.html">Terms</a>
and <a href="privacy.html">Privacy policy</a>.</p>
</div>
<script>
function buy(slot,name,price){{var o=document.getElementById('order');o.style.display='block';
document.getElementById('o_name').textContent=name;document.getElementById('o_slot').textContent=slot;
document.getElementById('o_amt').textContent='\\u20B9 '+price+'.00 (incl. taxes)';document.getElementById('o_amt2').textContent='\\u20B9 '+price;
o.scrollIntoView({{behavior:'smooth'}});}}
</script>
"""

for (fname, title), body in zip(
    PAGES, [HOME, ABOUT, PRICING, CHECKOUT, CONTACT, TERMS, PRIVACY, REFUND, SHIPPING]
):
    page(fname, title, body)
print("Built", len(PAGES), "pages in", OUT)

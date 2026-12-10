# VENDIGO website (Razorpay website approval)

Plain static site, no server needed. Pages: Home, About us, Pricing, Contact us,
Terms & conditions, Privacy policy, Refund & cancellation, Shipping & delivery.

## Change text
Edit the SETTINGS block (address, phone, email) or page text in `build_site.py`,
then run `python3 build_site.py`. Legal text is a template: review it before use.

## Publish free (Netlify Drop, about 2 minutes)
1. Open https://app.netlify.com/drop and sign up free (Google/GitHub login is fine).
2. Drag this `website` folder onto the page. It goes live at a link like `https://random-name.netlify.app`.
3. Site configuration > Change site name > `vendigo-velox` -> `https://vendigo-velox.netlify.app`.
4. To update later: Deploys > drag the folder again.

Alternative: Cloudflare Pages (dash.cloudflare.com > Workers & Pages > Create > Pages > Upload assets).

## URLs for Razorpay (replace the domain with yours)
- Website: https://vendigo-velox.netlify.app/
- About us: /about.html
- Contact us: /contact.html
- Pricing: /pricing.html
- Checkout flow: /checkout.html
- Terms & conditions: /terms.html
- Privacy policy: /privacy.html
- Refund & cancellation: /refund.html
- Shipping & delivery: /shipping.html

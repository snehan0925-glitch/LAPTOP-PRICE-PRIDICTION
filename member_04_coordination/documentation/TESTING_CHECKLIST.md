# Final Testing Checklist

- [ ] Install dependencies in a virtual environment.
- [ ] Start the app and open the home page.
- [ ] Confirm `GET /api/health` returns status `ok`.
- [ ] Confirm `GET /api/laptops` returns the 12 source catalogue rows.
- [ ] Submit a valid prediction from the website.
- [ ] Submit an invalid prediction payload and confirm HTTP 400.
- [ ] Search recommendations by budget and at least one filter.
- [ ] Try a budget with no matches and verify the empty state.
- [ ] Check the website at desktop and mobile widths.
- [ ] Record model metrics and clearly disclose the 12-row limitation.

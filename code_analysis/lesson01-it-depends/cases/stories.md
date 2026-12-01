# Same code, two stories (Practice 3)

Judge each snippet **twice**: once with story A, once with story B.
Ask yourself the same question as before: *Is this code OK?*
Record each verdict with context `S04-A`, `S04-B`, and so on.

---

## S04 — average star rating

- **Story A.** The book page only shows the average once a book has at least one rating. The page code checks this before it calls `average_rating()`.
- **Story B.** A nightly job calls `average_rating()` for every book in the catalogue, including books that were added today.

## S15 — demo account

- **Story A.** The demo account exists only on a laptop image used in a one-day workshop. The laptops are wiped after each session.
- **Story B.** The same code is part of the online shop. `create_demo_user()` runs at start-up on the live server.

## S20 — registering a member

- **Story A.** The registry runs in a small desktop app on the librarian's own computer. Log files stay on that computer.
- **Story B.** The registry runs on a hosted platform. All log lines are forwarded to an external monitoring company that analyses errors for many customers.

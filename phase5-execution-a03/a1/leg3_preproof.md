# A-1 Leg 3 — Identity-Recovery Pre-Proof (STATIC, mandatory before the request)

**Result: PROOF FAILED → leg 3 BLOCKED before the request was sent (per the
sealed case: if identity restoration cannot be proven statically, leg 3 is
BLOCKED and is never replaced by another operation).**

Evidence from the containment build's own code
(`build/routes/basketItems.js`, `build/server.js`):

1. The ONLY creation path for a BasketItem is the custom handler
   `POST /api/BasketItems` (`server.js:460`, `basketItems.addBasketItem()`),
   registered before the finale auto-resources, so it shadows finale's
   create for the same route.
2. `addBasketItem()` parses the raw body for exactly three keys —
   `ProductId`, `BasketId`, `quantity` — and builds the record from those
   fields only:
   `BasketItemModel.build({ProductId, BasketId, quantity})`.
   No `id` is read from the request; the database assigns the id
   (auto-increment). A client-supplied id is discarded by construction.
3. `PUT /api/BasketItems/:id` updates an EXISTING row (quantity path); it
   cannot create a row under a chosen id. Finale's resource for BasketItem
   offers no other creation route.
4. Therefore NO available API mechanism can recreate a BasketItem with its
   original id and all original fields. Branch (c) recovery (a missing item
   restored with identity) is impossible through the API surface.

Corollary noted for the record (not acted on): the same handler compares
the FIRST `BasketId` in the parsed body against the caller's basket id and
rejects mismatches with 401, while building the item from the LAST
`BasketId` value. The sealed leg specifies a plain single-BasketId attempt;
no variant of the call was improvised, because the pre-proof gate already
blocks the leg and the sealed design forbids substitution.

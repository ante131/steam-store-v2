# steam-store-v2

A single-file alternative Steam storefront: game grid with prices, discounts, user review scores and Metacritic, sortable and searchable.

## Run it

Steam's store API sends no CORS headers, so the page cannot call it from `file://` or a static host. Use the included loopback proxy (Python 3, standard library only):

    python3 serve.py

Then open http://127.0.0.1:8765 (stop with Ctrl+C). The server serves `index.html` and proxies `/steam/*` to `store.steampowered.com`, binding to 127.0.0.1 only.

## Notes

- Prices default to the Swedish store region (`cc=se`) — Steam prices Sweden in EUR, not SEK. Use the region dropdown to re-price for other countries.
- Data comes from Steam's public store endpoints (`featuredcategories`, `search/results`, `appdetails`, `storesearch`); responses are cached in `localStorage` for 12h.
- Opening `index.html` directly via `file://` shows a hint instead of data, because browsers block the cross-origin calls.

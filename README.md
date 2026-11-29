# steam-store-v2

A single-file alternative Steam storefront: game grid with prices, discounts, user review scores and Metacritic, sortable and searchable.

- Open `index.html` directly in a browser (no build, no server needed), or serve the folder with `python3 -m http.server`.
- Prices default to the Swedish store region (`cc=se`) — Steam prices Sweden in EUR. Use the region dropdown to re-price for other countries.
- Data comes from Steam's public store endpoints (`featuredcategories`, `search/results`, `appdetails`, `storesearch`); responses are cached in `localStorage` for 12h.
- To host it, enable GitHub Pages (Settings → Pages → Deploy from branch → `/root`) and open the Pages URL.

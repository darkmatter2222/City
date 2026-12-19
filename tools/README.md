# Browser checks

The game itself is only `../index.html`; these are development-only tools.

```sh
npm install
npx playwright install chromium
npm run capture
npm run regression
```

Screenshots and regression output are written to `../artifacts/`.

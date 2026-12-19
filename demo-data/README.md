# Demo traffic for the FactSet (Meridian) demo

Simulated Pendo traffic built with Andrew Wadford's `pendo-demo-environment-builder` skill, adapted for GitHub Pages and hash routes.

- `catalog.json`: every page and element of the site as Pendo sees it. `rules.json` holds the Pendo page and feature rules generated from it.
- `story.json`: 150 fictional `fs-` visitors across 6 firms and 6 FactSet roles, and the journeys they follow.
- `scripts/`: the skill's scripts. Balboa changes are marked "Balboa change" (hash-route page matching, `{tkr}` tickers).
- The GitHub Action `.github/workflows/demo-traffic.yml` sends one day per run, daily 5:17am PT, and stops after Tue 12/22.

Dry run locally: `node --experimental-strip-types scripts/injector.ts plan --story story.json --catalog catalog.json --day 0`
The app key comes from the `PENDO_APP_KEY` repo secret. Never commit `config.local.json`.

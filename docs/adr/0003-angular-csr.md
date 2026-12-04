# 0003. Angular with client-side rendering

- Status: Accepted
- Date: 2026-12-04
- Implemented: Yes (Angular 21.2, standalone components, signals, Tailwind CSS 4)

## Context
Forge Lab is an application behind no public URL, used for long sessions, and later packaged in a desktop shell. Search indexing and first-paint for anonymous visitors do not apply.

## Decision
Angular with client-side rendering only: standalone components, signals for state, native control flow, lazy-loaded feature routes.

## Consequences
- Static build output can be served by the API, a dev server, or a desktop shell, with no Node server at runtime.
- The streaming transcript is purely client-side state, which fits CSR.
- First load is a full bundle download, acceptable from local disk. Bundle budgets in `angular.json` keep it in check.

## Alternatives considered
**SSR or prerendering:** solves SEO and first paint, adds a server runtime and hydration complexity, and gains nothing here. **React or Next.js:** no product reason to switch from the team's strongest framework.

## Revisit when
A public, indexable surface is needed, for example shared conversation pages in a hosted edition.

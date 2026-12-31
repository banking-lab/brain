# Platform stack

Proposed on 31 December 2026 · Part of the new version of the technical design of [[First-Release]]. It goes with [[Platform-Architecture]] and lets nobody build.

This note names each tool and library with its version, the reason, and what was compared (DP11 in [[Design-Principles]]). The versions are the newest stable ones that the public registers showed on 31 December 2026, unless a line says otherwise. What a register does not say, above all *better* and *faster*, is a judgement and not a measurement. Nothing here was measured for this product.

A builder takes these versions into the lock files. A newer one is allowed by the way in [[Build-Quality]]. Another tool is a change of this note.

## Backend, in Rust

| Use | Choice | Why | Compared |
|---|---|---|---|
| Language | Rust 1.101.0, edition 2024 | The owner's choice. The version came out on 24 December | |
| Running many things at once | Tokio 1.55.1 | The other libraries of this list build on it | None is needed |
| HTTP server | axum 0.8.9 with tower-http 0.7.1 | Handlers are plain functions, made by the people of Tokio. Its version is below 1, so a new one can break a program | actix-web 4.25.2, as mature, with a way of its own to run things |
| Description of the API | utoipa 6.0.0 with utoipa-axum 0.3.0 | Makes the OpenAPI file of the running backend, to compare it with the contract | aide 0.15.1, no release since August 2025 |
| Database | SQLx 0.9.1 | The SQL stands in the program text and is tested against a real database when it is built | Diesel 2.4.1, which hides the SQL that this design relies on. SeaORM 2.0.4 for the same reason |
| Dates and zones | jiff 1.1.1 with jiff-sqlx 1.0.0 | Separate types for instant, day and zone. It can carry its own time zone data, so a run can fix the version | chrono 0.4.46, older and without these separate types for a day in a zone |
| JSON | serde 1.0.230, serde_json 1.0.158 | The usual choice | None |
| Signatures and hashes | aws-lc-rs 1.20.0 | Has Ed25519 and SHA256, and rustls uses it too, so there is one library for all of it | ed25519-dalek 3.0.0, a second library |
| TLS | rustls 0.23.49 | Written in Rust | OpenSSL, another language in the image |
| HTTP client | reqwest 0.13.6 | Built on the same parts | hyper 1.13.1 alone, more work |
| Errors | thiserror 2.0.28 | Types for each error | anyhow, which hides them |
| Telemetry | tracing 0.1.45, tracing-opentelemetry 0.34.0, opentelemetry 0.33.1 and opentelemetry-otlp 0.33.1 | The way of OpenTelemetry for Rust | None that speaks OTLP |

On 31 December these versions were built together with Rust 1.100.1, with one version of each of the large ones. utoipa knows only version 0.2 of jiff, so an instant needs a type of its own in the API. It has one anyway.

## SDK, command line and frontend, in TypeScript

| Use | Choice | Why | Compared |
|---|---|---|---|
| Language | TypeScript 7.1.2 as compiler, 6.0 beside it for ESLint | Version 7 is the new compiler. typescript-eslint 8.79.0 accepts only versions below 6.1 | Version 6 alone, which gets repairs only |
| Runtime | Node.js 26.15.1. The packages are also tested with 24.24.0 | Both are supported for a long time | Version 25, whose time is over |
| Packages | pnpm 12.31.0 | One store for all, strict on what a package may use | npm 12.2.3, enough for a bank that installs the packages |
| SDK code from the API file | Orval 8.57.0 with its `fetch` client | Made code from all four files, and the code passed the strictest type settings | `@hey-api/openapi-ts` 0.99.0: its code had 11 type errors under the same settings, and there was no release since June. openapi-typescript 7.13.0 makes types only |
| Building packages | tsdown 0.23.13 | Makes ES modules with their types | tsup and Rollup by hand |
| Testing packages | publint 0.3.25, `@arethetypeswrong/cli` 0.18.6, size-limit 14.3.0 | Files, types and size as a user gets them | |
| Command line | commander 15.1.0 | No libraries of its own | yargs 18.2.1 with six. The parser of Node.js alone, which makes no help texts |
| Pages | React 19.3.1 | React Aria Components needs it, and most builders and agents know it | Svelte 5.64.0 and Solid 2.0.6, smaller, with fewer ready parts for a screen reader |
| Parts for everybody | React Aria Components 1.23.0 | Its makers name the screen readers and browsers with which they test | Base UI 1.10.0, younger |
| Data on a page | TanStack Query 5.109.0 and TanStack Router 1.172.1 | Typed, and the rules on repeating can be set | React Router 8.5.5 |
| Build of the pages | Vite 8.4.6 | | Next.js, which needs a server that draws pages |
| Styles | CSS files with named values, built by Vite | No library, and a brand is a set of values | Tailwind CSS, whose classes would carry the brand into every page |

## Checks and tests

| Use | Choice | Why | Compared |
|---|---|---|---|
| Lint for TypeScript | ESLint 10.17.0, typescript-eslint 8.79.0, eslint-plugin-react-hooks 7.1.1 | The owner named ESLint | oxlint 1.100.0 is faster by the numbers of its makers and works with TypeScript 7. It can come later as a second, fast check |
| Form | Prettier 3.10.3, rustfmt | One form for each language | Biome 2.6.12, which would do both jobs without ESLint |
| Lint for Rust | Clippy of the same Rust | | |
| Tests for TypeScript | Vitest 5.1.2 with its measure for coverage | Works with Vite | The test program of Node.js, without pages |
| Tests in a browser | Playwright 1.66.1 with axe 4.14.1 | Three browser engines | Cypress |
| Tests for Rust | cargo-nextest 0.9.155, proptest 1.12.0, testcontainers 0.29.2 | Fast, made-up sequences, a real database | |
| Measure for Rust | cargo-llvm-cov 0.9.4 | Lines, functions and regions. Branches only with an unfinished version of Rust | |
| Does a test notice? | cargo-mutants 27.1.0, StrykerJS 10.3.0 | | |
| API | Redocly CLI 2.99.0 for the form, oasdiff 1.47.0 for a break, Schemathesis 4.36.5 for calls against the running backend | Three different questions | Spectral 6.17.1 in place of the first |
| Libraries | cargo-deny 0.22.3, `pnpm audit`, knip 6.59.0 | Weaknesses, licences, what nobody uses | cargo-audit 0.23.0, only the first |
| Images and secrets | Trivy 0.77.0, Syft 1.58.0, Gitleaks 8.30.1 | Weaknesses, list of parts, secrets in the text | |
| Versions and changes | Changesets 3.2.0 | A line for each change, written with it | |
| Commands | just 1.60.0 | One list of commands for both languages | Make |

eslint-plugin-jsx-a11y is left out, because its last version accepts ESLint only up to 9. axe on the finished pages takes its place.

## What runs beside the programs

| Use | Choice | Why | Compared |
|---|---|---|---|
| Database | PostgreSQL 18.7 | Supported until 14 November 2030 | 19.0, out since 19 November 2026. It has had no repair version yet, and nothing here needs what is new in it |
| Web server of `edge` | nginx 1.30, the image without rights of an administrator | Files, a way to the backend and limits, with settings that everybody knows | Caddy 2.11.9, simpler, with certificates from the internet that nobody needs here |
| Base of the images | Debian 13 *slim* to build. For the Rust programs an image with nothing but the program and its certificates | Little to attack | Alpine, with another C library |
| Starting containers | Docker Compose | One computer | Kubernetes, made for many computers |
| Telemetry | OpenTelemetry Collector 0.167.0 | Takes OTLP and can drop fields | A collector of one maker |
| Pictures in the lab | `grafana/otel-lgtm` 0.44.0 | One container in place of five. Made for tests | Prometheus, Loki, Tempo and Grafana one by one, for a real bank |
| Cache, broker, search | None | No need is known, see [[Platform-Architecture]] | Redis and Valkey, Kafka and NATS |

## Standards

OpenAPI 3.1.1, JSON Schema 2020-12, RFC 9457 for problems, RFC 9110 for `ETag` and `If-Match`, RFC 8594 for `Sunset`, RFC 8252 and RFC 9700 for the sign-in of a program, W3C Trace Context, OTLP, WCAG 2.2. `Idempotency-Key` is a draft of the IETF.

## Sources and limits

Read on 31 December 2026. Where the day of a stored copy was known, it stands here. A page describes its product and proves nothing about this design.

| Used for | Source | Limit |
|---|---|---|
| Versions, days, licences and what each package accepts | [npm registry](https://registry.npmjs.org/orval), one address for each package | The address of one package as an example |
| The same for Rust | [crates.io](https://crates.io/api/v1/crates/axum), one address for each crate | The same |
| Version of Rust and its day | [Rust, stable channel](https://static.rust-lang.org/dist/channel-rust-stable.toml) | |
| Versions of Node.js | [Node.js, list of releases](https://nodejs.org/dist/index.json) | |
| Versions of images | [Docker Hub, PostgreSQL](https://hub.docker.com/_/postgres), one address for each image | |
| Version 7 without an interface for other programs, and version 6 beside it | [Microsoft, Announcing TypeScript 7.0, 8 July 2026](https://devblogs.microsoft.com/TypeScript/announcing-TypeScript-7-0/) | Written before 7.1. Copy of 30 December |
| typescript-eslint and version 7 | [typescript-eslint, issue 12518](https://github.com/typescript-eslint/typescript-eslint/issues/12518) | A word of a maintainer of 8 July. The register confirms the limit for 8.79.0. Copy of 28 December |
| Speed of the checks of oxlint | [Oxc, Type-aware linting stable, 22 July 2026](https://oxc.rs/blog/2026-07-22-type-aware-linting-stable) | Numbers of its makers |
| What cargo-llvm-cov measures | [cargo-llvm-cov, README](https://github.com/taiki-e/cargo-llvm-cov) | Day of the copy unknown |
| What otel-lgtm is for | [Grafana, docker-otel-lgtm](https://github.com/grafana/docker-otel-lgtm) | Copy of 30 October |
| OpenTelemetry in a browser is unfinished | [OpenTelemetry, JavaScript](https://opentelemetry.io/docs/languages/js/index.md) | Therefore the pages have none. Copy of 30 December |
| Tests of React Aria with screen readers | [React Aria, Quality](https://react-aria.adobe.com/quality) | A word of its makers. Copy of 30 December |
| Return address of a program | [RFC 8252, section 7.3](https://www.rfc-editor.org/rfc/rfc8252.txt) | |
| PKCE and no password for a program | [RFC 9700](https://datatracker.ietf.org/doc/html/rfc9700) | The last part of the text was not read |
| Problems | [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.txt) | |
| End of a version | [RFC 8594](https://www.rfc-editor.org/rfc/rfc8594.txt) | Informational |
| Call ID | [IETF, Idempotency-Key, draft 09, 21 November 2026](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/) | A draft that expires on 25 May 2027 |
| Form of the API file | [OpenAPI 3.1.1](https://spec.openapis.org/oas/v3.1.1.html) | |
| Contrast | [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | Only the numbers for contrast were looked up |
| Steps of CI by full commit, least rights | [GitHub Docs, Secure use of Actions](https://docs.github.com/en/actions/reference/security/secure-use) | Copy of 29 November |

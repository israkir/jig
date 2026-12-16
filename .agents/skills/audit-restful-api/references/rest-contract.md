# REST standard

The application's OpenAPI document is the live contract. An existing API that is consistent and documented keeps its style: judge it against its own conventions first, and against these rules where it is silent.

Default target: correct resources, verbs, and status codes. Hypermedia is worth its cost only when clients you do not control discover transitions at run time (API12).

| Id | Severity | Rule |
|----|----------|------|
| API1 | mandatory | A response is a representation, not an ORM row or a domain object. Internal fields, table names, and internal enums stay out. |
| API2 | recommended | A URI names a resource: plural nouns, lower case, kebab-case, no file extension, one trailing-slash convention. Filters and sorting are query parameters. Nest only when the child cannot exist without the parent. |
| API3 | recommended | An action that is not create, read, update, or delete is a transition resource (`POST /tickets/{id}/cancellation`) or a `PATCH` of the status field. A verb path such as `/tickets/{id}/cancel` is a finding in a new API. In a published one it is a rename that needs a version. |
| API4 | mandatory | Methods keep their meaning. `GET` and `HEAD` change nothing and take no body. `PUT` replaces, `PATCH` changes part, `DELETE` removes, and both `PUT` and `DELETE` are safe to repeat. `POST` creates or starts something, and one that charges or sends accepts an idempotency key. |
| API5 | mandatory | Status codes tell the truth. Never `200` with an error body, including through a gateway. |
| API6 | mandatory | Errors use one shape across every route: RFC 9457 `application/problem+json`, or the envelope the project already documents. It carries a stable code, a safe message, the request id, and field details for validation. `../../audit-observability/references/observability-contract.md` (OBS5) sets what it must not contain. |
| API7 | mandatory | Input is validated against the schema: wrong media type `415`, malformed `400`, invalid values `422` (or `400`, chosen once). The policy for unknown fields is documented. |
| API8 | mandatory | Authentication is checked on every request. A token or a server-side session are both acceptable. The session lives in a shared store, so any instance can serve any request and logout revokes it, as SEC2 in `../../audit-security/references/security-contract.md` requires. |
| API9 | recommended | Money and exact decimals are strings with a documented precision. Instants are ISO 8601 UTC, and the field name states the moment: `occurred_at`, `published_at`, `as_of`, `served_at`, `edited_at`. `updated_at` alone does not say which. A missing value is `null` with a reason, not `0`. |
| API10 | recommended | A collection that can grow is paginated, with a cursor when rows move, a capped page size, and a wrapper (`items` and the next cursor). Sort and filter fields are an allow-list. |
| API11 | recommended | A safe read states its caching: `ETag` or `Last-Modified` with `304` where a client polls, and `private` or `no-store` for one user's data. A conflicting write uses `If-Match` and `412`, or a version field and `409`. |
| API12 | conditional | When third parties write clients you do not control, responses carry links (`self`, `next`, and the transitions allowed now) in one documented format. An API whose only client ships with it does not need them, and their absence is not a finding. |
| API13 | mandatory | OpenAPI covers every route: summary, auth, request and response schemas, and errors. It is generated from the code or checked against it, and the examples match real output. |
| API14 | mandatory | A breaking change (a removed field, a new required input, a changed meaning or nullability) gets a new version or a stated expand-and-contract plan. Adding an optional field is not breaking. |

## Status codes

| Code | When |
|------|------|
| 200, 201, 202, 204 | Success with a body; created, with `Location`; accepted and not finished, with where to look; success with no body |
| 304 | The client's copy is current |
| 400, 401, 403, 404 | Malformed; not authenticated; not allowed; absent, or hidden on purpose |
| 409, 412, 415, 422, 429 | State conflict; failed precondition; wrong media type; invalid values; rate limited, with `Retry-After` |
| 500, 502, 503, 504 | Our fault, no internals; the upstream failed; not ready; the upstream timed out |

## Evidence

API1: a response model and the row it hides. API2 and API3: the route list. API4 and API5: one request per method, and one failure through each gateway. API6 and API7: the 4xx and 5xx bodies of two different routes. API8: the dependency or middleware that checks it. API9: one money field and one time field. API10: the largest collection. API11: the headers of a polled read. API12: who writes the clients. API13: the spec path and the check that keeps it true. API14: the spec diff.

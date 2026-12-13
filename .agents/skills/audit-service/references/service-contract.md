# Third-party service standard

This file is the standard for calling a vendor from application code. A project cites it from `AGENTS.md` and states only its own vendor, version, docs URL, and sandbox base URL.

The official reference is the vendor's documentation for the version the code calls: the versioned guide, the changelog, and the API or SDK reference that vendor publishes. The pinned version is the SDK version in the manifest, or the API version the request sends when there is no SDK.

| Id | Severity | Rule |
|----|----------|------|
| I1 | recommended | Name the vendor, the product, and the pinned version before the first call. Read that version's official reference for the operation you will call, and record the URL. Pin a version the vendor still documents as supported. A different major, a blog, or a remembered shape is not the reference. A deprecated pin is one line under Exceptions, naming the vendor's replacement and why this pin stays. |
| I2 | recommended | Send one real request to the vendor's sandbox or test mode and read the real response before the client is finished. The credential is one the process already holds, or the user runs the call and returns the redacted response. Keep the method, the path, the headers the reference marks required, the body, the status, and the body shape. The captured exchange omits credentials and the account data the reference marks sensitive. |
| I3 | recommended | The client sends the request and accepts the response that I2 captured and that the official reference describes for the pinned version. Where the reference and the captured exchange disagree, the captured exchange of that version wins, and the disagreement is one line in `AGENTS.md`. |
| I4 | recommended | Use the vendor's maintained SDK for this language when that version publishes one. Otherwise call the versioned HTTP API. Pin the SDK or the API version in the manifest. One product has one client. |
| I5 | mandatory | A credential follows the secrets standard. Sandbox and production credentials live in different stores. Logs, errors, and fixtures omit the credential and the account data the reference marks sensitive. The agent does not decrypt the store and does not place a key in source or in a command argument. |
| I6 | mandatory | An operation that creates, charges, or sends carries the idempotency key the official reference documents. A webhook handler checks the signature the reference documents before it reads the body. The same event id applied twice has one effect. When the reference documents a delivery window, a delivery outside it is rejected. |
| I7 | mandatory | Every outbound call sets a timeout. A retry uses only the methods and status codes the official reference marks safe, backs off, and honors the vendor's rate-limit signal. Vendor failures become the application's error envelope. The caller does not receive the vendor body. |
| I8 | recommended | The default test run does not call the vendor. A test of our mapping uses a fixture recorded from the I2 exchange. A live call uses the `live` marker and stays out of the verify command. |
| I9 | recommended | `AGENTS.md` names the vendor, product, pinned version, docs URL, and sandbox base URL. The integration is unfinished while I2 has neither a redacted exchange nor a recorded reason the sandbox could not be reached. |

## Evidence

I1: the docs URL and the version in `AGENTS.md`, matched to the manifest pin. I2 and I3: the redacted exchange, or the recorded reason, and the client that sends that shape. I4: one dependency and one client module. I5: the secrets schema section, with no value printed. I6: the idempotency header and the signature check on the webhook route. I7: the timeout and the error mapping. I8: the fixture and the absence of a vendor host in the default test run. I9: the `## Services` section.

A vendor with no sandbox records that under `## Exceptions` and uses a fixture the vendor publishes for the pinned version.

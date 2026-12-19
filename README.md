# PC-4114. Which collision data can predict registry?

The proof gives an inverse limitation in steady Smoluchowski transport. Reflecting an interaction profile across a solvent layer preserves the collision rate for every rotational diffusivity and several equilibrium observables. The mean registry cosine at contact can nevertheless have opposite signs. The proof gives explicit finite-amplitude margins, a construction for arbitrarily many reversals in the ordering between two profiles, and a restricted extension to nonuniform radial forces.

The script uses only Python 3 standard modules and requires assertions enabled. Its first part checks the conservative bounds by exact rational arithmetic. Its second part compares two independent boundary-value solves for each of three grid sizes, using real-even Fourier modes and radial finite differences. This second part is illustrative. No grid extrapolation enters the analytical result.

The prediction concerns first contact under a replenishing reservoir. A common, explicitly stated one-shot angular rule translates those contact statistics to fusion probabilities. No experimental fit or multi-material validation is claimed.

## Reproduction and provenance

Run `sh verify.sh` in this directory. The recorded output is in [check_output.txt](check_output.txt). The derivation is in [proof.md](proof.md) and the research summary in [log.md](log.md).

[Timestamped research trajectory](trace/events.jsonl) includes the recoverable research tool calls, their outputs and final verification. Each row is one pair. Timestamps are in UTC. Some earlier batch commands cover several problems. Earlier screening results need not be part of the proof. Event names beginning with C refer to Codex, A to Antigravity. The last row records a fresh run of the packaged check. Failed attempts are retained where logged. The source harness may have truncated output. External works may be represented by their locators. Private conversation, internal reasoning, unrelated operations, local identifiers and access details are excluded or redacted. Historical commands depend on session state and should not be executed.

Original text and data are offered under CC BY 4.0 and original code under Apache-2.0. External sources remain subject to their own terms.

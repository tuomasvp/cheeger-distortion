# The Exponential Rate of Cheeger Distortion Under Abelianization — Verification Replay

This archive contains the audited Markdown manuscript (`Cheeger_Distortion.md`) and a pure-standard-library Python verification script (`verify.py`) checking finite algebraic, matrix, trigonometric, and binary-cycle identities referenced in the paper. No theorem in the paper relies on computation.

## Reproduce the checks

```sh
python3 -I replay.py
```

Requires Python 3.10+ standard library only.

## Rebuild deterministically

```sh
python3 -I package.py
```

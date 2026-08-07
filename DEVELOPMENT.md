# Local development status

This branch contains the local MOVA/Dreame mowing-direction implementation
ported from a live Home Assistant test instance.

## Scope

- Decode direction mode from the mower PRE preference record.
- Decode the base mowing angle.
- Expose the Checkerboard next-run preview as a 90-degree line-orientation
  rotation normalized modulo 180 degrees.
- Preserve the existing preference record for future guarded writes.
- Add synthetic unit tests for the protocol indexes and preview calculation.

## Validation

- Python 3.14 source compilation passes.
- The repository's `./run_test.sh` was run with the available GCC 12 toolchain.
  Mypy passed for the main codebase and dev directory. Pytest reported 663
  passing tests and one unrelated pre-existing mission-completion timestamp
  failure; the direction-specific entity-count expectation was updated for the
  new control.
- No credentials, raw cloud payloads, serial numbers, tokens, or personal HA
  configuration are included in this branch.

## Live field evidence

A private local note records a field validation on a MOVA LiDAX Ultra 2000 AWD.
It is intentionally not included here because it contains instance-specific
information. The reusable tests in this branch use synthetic records only.

## Intended review boundary

This branch should be reviewed as protocol/entity support, not as a dashboard
or personal Home Assistant configuration change. Dashboard helpers, ordered
zone scripts, and personal automations remain outside the repository.

No upstream push or pull request has been made.

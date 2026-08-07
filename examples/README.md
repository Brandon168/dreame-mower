# Examples

These files are illustrative examples, not drop-in Home Assistant configuration.

`lovelace-mower-dashboard.yaml` shows a migration-safe dashboard layout for the
legacy `dreame_mower` integration:

- one `Mower activity` headline instead of repeating the same state as mower
  state, operational status, and current task;
- one compact `Power` card containing battery and charging state;
- a separate `Run context` section for task lifecycle and progress;
- explicit run actions with confirmation;
- ordered multi-zone controls kept separate from single-target controls;
- map and diagnostic detail separated from the at-a-glance summary; and
- persistent settings kept separate from run targeting.

The status hierarchy is intentional:

- **Activity** answers what the machine is doing physically now.
- **Power** answers how much charge is available and whether charging is active.
- **Run context** answers the task lifecycle and progress.
- **Detail** preserves vendor status and diagnostic values without giving them
  equal weight to the activity headline.

Every entity ID is a placeholder. The example intentionally contains no
credentials, tokens, hostnames, serial numbers, coordinates, personal zone
names, or account-specific data. Replace the example entity IDs with entities
created by this integration and adapt the supporting scripts/automations to the
installed mower model.

If migrating to `dreame_lawn_mower`, do not mix both integrations' status
entities in one summary grid. Use the companion example from that repository,
which adds current-zone, connectivity, dock, and conditional fault context.

# Communications Link Overlay & Mailbox State Machine Audit

## State Transitions
- **STATE_0_ISOLATED (mailbox_triggered = False):** Telemetry is cached locally; external UDP multicast CoT emission is strictly blocked ("").
- **STATE_1_AUTHORIZED (mailbox_triggered = True):** Operator mailbox confirmation unlocks CoT XML serialization and multicast dispatch.

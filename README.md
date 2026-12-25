# Balancing robot simulation

Simulate a feedback controller recovering from a disturbance to an inverted pendulum.

**Python 3.10+ · Standard library** · Project milestone April 2026

## Run locally

From the repository directory, run

~~~sh
python balance.py
python -m unittest -v
~~~

## What to check

A push at one second changes the angular velocity. Compare the tilt at 1.15 and 4 seconds. Try a lower damping gain to explore overshoot. Torque is normalized in this model.

## Data flow

```mermaid
flowchart LR
  A["Initial tilt and push"] --> B["Feedback controller"] --> C["Tilt samples"]
```

## Validation

The regression test measured tilt above 1 degree after the push and below 0.01 degrees at four seconds.

## Design decision

An external push changes angular velocity. Damping reduces the response while a limit bounds the corrective torque.

## Next step

Compare settling times over a grid of damping gains.

---

Standalone reconstruction using sample inputs. [Engineering portfolio](https://ryannguyen14-04.github.io/)

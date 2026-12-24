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

---

Standalone reconstruction using sample inputs. [More projects by Ryan Nguyen](https://github.com/ryannguyen14-04)

"""Small-angle inverted pendulum with a simulated push at one second."""
import math


def simulate(degrees=6, kp=34, kd=8):
    angle, rate, dt = math.radians(degrees), 0., .01
    for i in range(401):
        if i == 100:
            rate += .45
        torque = max(-8, min(8, -kp * angle - kd * rate))
        yield i * dt, math.degrees(angle), torque
        rate += (16 * math.sin(angle) + torque) * dt
        angle += rate * dt


if __name__ == "__main__":
    print("seconds,tilt_deg,control")
    for t, tilt, control in list(simulate())[::10]:
        print(f"{t:.2f},{tilt:.3f},{control:.3f}")

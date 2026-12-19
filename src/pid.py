# The brain that holds a motor where you want it, and a pretend motor to try it on.


# P looks at the error now, I at the past, D at where it is heading.
class PID:
    def __init__(self, kp, ki, kd, out_min, out_max):
        self.kp, self.ki, self.kd = kp, ki, kd
        self.out_min, self.out_max = out_min, out_max
        self.integral = 0.0
        self.last_measured = None

    # One decision: how hard do we push right now?
    def update(self, target, measured, dt):
        if dt <= 0:
            raise ValueError("dt must be bigger than 0")
        error = target - measured
        integral = self.integral + error * dt

        # D uses the measured value, not the error. A new target would make the error jump.
        speed = 0.0 if self.last_measured is None else (measured - self.last_measured) / dt
        self.last_measured = measured

        wanted = self.kp * error + self.ki * integral - self.kd * speed
        output = max(self.out_min, min(self.out_max, wanted))

        # At the limit more pushing does not help. Keep the sum only if it brings us back from the limit.
        if output == wanted or (wanted > output) == (error * self.ki < 0):
            self.integral = integral
        return output


# Lets the brain drive the pretend motor and writes down what happens.
def simulate(pid, target, seconds, dt=0.01):
    """The motor slows down by itself, so it needs a constant push to keep its speed."""
    speed, history = 0.0, []
    for _ in range(round(seconds / dt)):
        speed += dt * (pid.update(target, speed, dt) - speed)
        history.append(speed)
    return history

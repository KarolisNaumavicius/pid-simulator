# Try your own P, I and D and see what the motor does.

import argparse
import math
import sys

from chart import draw
from pid import PID, simulate


def number(text):
    value = float(text)
    if not math.isfinite(value):
        raise argparse.ArgumentTypeError("must be a normal number")
    return value


# When did it come close to the target and stay there?
def settling_time(history, target, seconds, tolerance=0.02):
    near = abs(target) * tolerance
    for i in range(len(history) - 1, -1, -1):
        if abs(history[i] - target) > near:
            return None if i == len(history) - 1 else (i + 1) / len(history) * seconds
    return 0.0


def main():
    p = argparse.ArgumentParser(description="PID simulator")
    p.add_argument("--kp", type=number, default=4)
    p.add_argument("--ki", type=number, default=3)
    p.add_argument("--kd", type=number, default=0)
    p.add_argument("--target", type=number, default=10)
    p.add_argument("--seconds", type=number, default=5)
    p.add_argument("--limit", type=number, default=20, help="the strongest push, normally 20")
    args = p.parse_args()
    if not 0.1 <= args.seconds <= 1000 or args.limit <= 0:
        p.error("use 0.1 to 1000 seconds and a limit above 0")

    history = simulate(PID(args.kp, args.ki, args.kd, -args.limit, args.limit), args.target, args.seconds)
    if not all(abs(v) < 1e9 for v in history):
        print("The motor went crazy. Try smaller numbers.", file=sys.stderr)
        return 1
    print(draw(history, args.target))
    print(f"\nend: {history[-1]:.2f}, target: {args.target:g}")
    settled = settling_time(history, args.target, args.seconds)
    print("did not settle on the target" if settled is None else f"settled after {settled:.2f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())

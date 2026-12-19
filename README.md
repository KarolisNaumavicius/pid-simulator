# PID simulator

Python, no extra packages

Shows what P, I and D do before you touch a real motor. Change the numbers and watch the line.

    $ python3 src/main.py --kp 1 --ki 8
       12.06 |             ******
             |           **      **
             |          *          ***                *************
       10.00 |---------*--------------****************-------------***********
             |        *
             |       *
             |      *
             |     *
             |
             |    *
             |   *
             |
             |  *
             |
             | *
        0.00 |*

    end: 9.96, target: 10
    settled after 2.89 s

The `-` line is the target, the `*` line is the motor speed.

## Things to try
| Command | What you see |
|---|---|
| `--ki 0` | P alone stops at 8 instead of 10. It needs an error to keep pushing |
| `--kp 4 --ki 3` | I removes the rest of the error |
| `--kp 1 --ki 8` | Too much I: it goes over the target and comes back |
| `--limit 5` | The motor is too weak. The target is never reached |

Run `python3 src/main.py -h` for all the options.

## Two details that matter on a real motor
- **Windup**: while the motor is at its limit, the sum in I could grow forever, and then the motor would fly past the target. Here the sum stops growing at the limit.
- **D looks at the measured value**, not at the error. Otherwise every new target would give the motor a kick.

The motor in the simulation is very simple. Numbers that work here are only a starting point for a real one.

## Tests
    make test

## About
Built with AI help. I'm using it to learn and extend it.

Licence: [MIT](LICENSE)

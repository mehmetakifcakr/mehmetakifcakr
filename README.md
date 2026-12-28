# Mehmet Akif Çakır

I'm a **Mechatronics Engineering student at Manisa Celal Bayar University**. I write Python tools to check sensor data and measure control responses, build embedded decision logic in Rust (`no_std`), and use JavaScript to explore mechanism geometry.

I'm looking for **internships in robotics, embedded software or control systems** and welcome open-source collaborations.

[Portfolio](https://macakr.me/) · [CV](https://macakr.me/cv/) · [LinkedIn](https://www.linkedin.com/in/ma-cakr/) · [Email](mailto:mehmetakifcakrr@gmail.com) · [ORCID](https://orcid.org/0009-0008-9355-7559)

## Can a four-bar linkage miss by 1 mm?

In **Pivot Margin**, the nominal design closes with 1 mm to spare. Allow ±0.5 mm on each link and one possible assembly needs 156 mm of reach at 180° but has only 155 mm.

[**Inspect the gap at 180°**](https://macakr.me/pivot-margin/?angle=180&view=worst) · [Source and equations](https://github.com/mehmetakifcakr/pivot-margin) · [CI](https://github.com/mehmetakifcakr/pivot-margin/actions/workflows/ci.yml)

<a href="https://macakr.me/pivot-margin/?angle=180&amp;view=worst"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mehmetakifcakr/pivot-margin/main/preview.svg">
  <img src="https://raw.githubusercontent.com/mehmetakifcakr/pivot-margin/main/preview.svg" width="100%" alt="Four-bar linkage and closure margin before and after changing the coupler">
</picture></a>

Select **Try 120 mm coupler**. The worst-case margin increases to **+24 mm**.

## Embedded systems and control

**[RecoverTick](https://github.com/mehmetakifcakr/recovertick) · Rust**  
What should a controller do when a motor is unavailable? The [simulated motor](https://github.com/mehmetakifcakr/recovertick/blob/main/examples/motor.rs) retries at ticks 4 and 7, then verifies the decision log by replaying it. Run `cargo run --example motor --locked`. [CI](https://github.com/mehmetakifcakr/recovertick/actions/workflows/ci.yml) · [Licenses](https://github.com/mehmetakifcakr/recovertick#license)

**[Step Response Lab](https://github.com/mehmetakifcakr/step-response-lab) · Python**  
Run `python3 step_response_lab.py examples/sample.csv`. The included trace gives a 10–90% rise time of **0.87 s**, a settling time of **1.4 s** and **1%** overshoot. [CI](https://github.com/mehmetakifcakr/step-response-lab/actions/workflows/ci.yml)

## Signals and timing

Run each example from its repository root with Python 3.10 or newer.

- **[FIFO Phase](https://github.com/mehmetakifcakr/fifo-phase)** — Run `python3 fifo.py burst.csv --period-us 5 --batch 5`. Shifting the first read by **2 µs** raises peak occupancy from **3 to 5 bytes** for the same burst. [CI](https://github.com/mehmetakifcakr/fifo-phase/actions/workflows/test.yml)
- **[Debounce Window](https://github.com/mehmetakifcakr/debounce-window)** — Run `python3 debounce.py examples/press.json`. Delays of **81–130 µs** filter the initial bounce and meet both timing targets. Add `--delay 80` to see the early press. [CI](https://github.com/mehmetakifcakr/debounce-window/actions/workflows/test.yml)
- **[Encoder Edge Audit](https://github.com/mehmetakifcakr/encoder-edge-audit)** — Run `python3 encoder.py jump.csv`. At **10 µs**, both bits change from `00` to `11`. The decoder flags the direction as ambiguous. [CI](https://github.com/mehmetakifcakr/encoder-edge-audit/actions/workflows/ci.yml)
- **[PWM Timer Planner](https://github.com/mehmetakifcakr/pwm-timer-planner)** — [Try the 16 MHz example](https://github.com/mehmetakifcakr/pwm-timer-planner#try-a-16-mhz-timer). A prescaler of 64 and TOP of 249 produce **1 kHz** with 250 counts per period. [CI](https://github.com/mehmetakifcakr/pwm-timer-planner/actions/workflows/ci.yml)
- **[Sensor Log Audit](https://github.com/mehmetakifcakr/sensor-log-audit)** — Run `python3 sensor_log_audit.py examples/sample.csv --period 1`. Change one timestamp in a copy and rerun the check to see how it reports gaps. [CI](https://github.com/mehmetakifcakr/sensor-log-audit/actions/workflows/ci.yml)

[More robotics and CAD projects](https://macakr.me/projects/) · [Türkçe portföy](https://macakr.me/tr/)

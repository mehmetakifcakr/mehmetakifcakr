<img src="./assets/grid/header.svg" width="100%" alt="Mehmet Akif ÇAKIR — Mechatronics engineering student in Izmir, Türkiye" />

<img src="./assets/grid/about.svg" width="100%" alt="Control experiments, sensor logs, embedded recovery and robotics at Manisa Celal Bayar University" />

<img src="./assets/grid/stack.svg" width="100%" alt="Python, Rust, C++, Arduino, ESP32, Git, GitHub Actions and CAD" />

## Featured projects

<p align="center">
  <a href="https://github.com/mehmetakifcakr/recovertick"><img src="./assets/grid/recovertick.svg" width="49%" alt="RecoverTick — Bound retries and replay decisions in an embedded controller." /></a>
  <a href="https://github.com/mehmetakifcakr/step-response-lab"><img src="./assets/grid/step-response-lab.svg" width="49%" alt="Step Response Lab — Measure rise time, settling time and overshoot from a CSV capture." /></a>
</p>
<p align="center">
  <a href="https://github.com/mehmetakifcakr/sensor-log-audit"><img src="./assets/grid/sensor-log-audit.svg" width="49%" alt="Sensor Log Audit — Find gaps, invalid samples and timestamp errors before analysis." /></a>
  <a href="https://github.com/mehmetakifcakr/OpenRobotKit"><img src="./assets/grid/OpenRobotKit.svg" width="49%" alt="OpenRobotKit — Explore a Python motor interface for robotics prototypes." /></a>
</p>

### Choose a PWM timer setting

[PWM Timer Planner](https://github.com/mehmetakifcakr/pwm-timer-planner) compares frequency error and duty resolution. From the project root, run `python3 timer.py 16000000 1000 --bits 8 --divisors 1 8 64 256 1024`. A divider of **64** and TOP of **249** give exactly **1 kHz** under the single-slope model.

### Check an encoder trace

[Encoder Edge Audit](https://github.com/mehmetakifcakr/encoder-edge-audit) flags ambiguous transitions in quadrature encoder logs. With Python 3.10+, try the two synthetic captures:

```sh
git clone https://github.com/mehmetakifcakr/encoder-edge-audit.git
cd encoder-edge-audit
python3 encoder.py sample.csv
python3 encoder.py jump.csv
```

The first capture gives **4 net edges**. The second flags a two-bit jump at **10 µs** and exits with status 1 because the direction is ambiguous.

### Run a control experiment

```sh
git clone https://github.com/mehmetakifcakr/step-response-lab.git
cd step-response-lab
python3 step_response_lab.py examples/sample.csv --json
```

On the bundled synthetic capture, the 10–90% rise time is **0.87 s**, settling time is **1.40 s** with a 2% band, and overshoot is **1%**. Requires Python 3.10+.

## Open-source activity

<a href="https://github.com/mehmetakifcakr?tab=overview">
  <img src="./contrib-heatmap.svg" width="100%" alt="Public activity, language percentages and longest streak in the displayed calendar" />
</a>

<p align="center">
  <a href="https://mehmetakifcakr.github.io/mehmetakifcakir.github.io/">Portfolio</a> ·
  <a href="https://www.linkedin.com/in/ma-cakr/">LinkedIn</a> ·
  <a href="mailto:mehmetakifcakrr@gmail.com">Email</a> ·
  <a href="https://orcid.org/0009-0008-9355-7559">ORCID</a>
</p>

<img src="./assets/grid/footer.svg" width="100%" alt="git push origin main · Everything up-to-date" />

<sub>Language shares use bytes across public, non-fork repositories. Repo and star counts cover the same projects. Contributions and streaks cover the dates shown. Updated daily via GitHub Actions. · Visual inspiration: <a href="https://striped-carriage-b4a.notion.site/Github-Readme-437a8b9a2ac6804d831cdb22b9b22556">Github Readme.</a></sub>

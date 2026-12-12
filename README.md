\# Tyre Degradation \& Pit-Stop Timing: 2024 Spanish Grand Prix



\*\*Research question:\*\* How do tyre degradation and pit-stop timing influence race performance?



!\[Tyre degradation by compound](figures/degradation.png)



\## Key findings



\- \*\*Degradation was similar across compounds:\*\* about 0.07 s/lap for Soft, Medium and Hard after fuel correction. This race does not separate them statistically (p ≥ 0.79).

\- \*\*A pit stop costs about 22.7 s net.\*\* A stop pays back when tyre age × laps remaining exceeds roughly 310.

\- \*\*Earlier stops won the stop window, but fresh final-stint tyres decided the teammate battles\*\* (Hamilton over Russell, Leclerc over Sainz). Two pairs only, so this is an observation, not a test.



\## Method



1\. Pull lap, stint, pit and race-control data from the \[OpenF1 API](https://openf1.org) (session 9539).

2\. Build tyre age from stint tables; remove lap 1, in/out-laps and laps over 107% of a driver's median (1,205 clean laps remain).

3\. Fuel-correct lap times (assumed 0.04 s/lap) and fit a linear degradation slope per stint.

4\. Compare compounds with confidence intervals and Welch t-tests.

5\. Estimate net pit loss and a break-even rule; compare teammates' stop timing.



\## Charts



| Strategy timeline | Gap to winner |

|---|---|

| !\[Strategies](figures/strategy\_timeline.png) | !\[Gap](figures/gap\_to\_winner.png) |



\## Limitations



One race; two teammate pairs; an assumed fuel effect; traffic and tyre cliff not modelled; no safety cars or VSC appear in the race-control feed, but local yellows are not recorded in it either.



\## Data note



FastF1 now requires an F1TV subscription for new timing downloads, so this project uses OpenF1, which serves historical data (2023 onward) without authentication. Raw tables are saved in `data/`, so the notebook runs without calling the API.



\## Run it



```bash

git clone https://github.com/tsonica07/f1-tyre-strategy.git

cd f1-tyre-strategy

python -m venv venv

source venv/Scripts/activate   # Windows Git Bash; use venv/bin/activate on Mac/Linux

pip install -r requirements.txt

jupyter notebook notebooks/analysis.ipynb

```


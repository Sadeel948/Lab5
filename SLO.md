# SLO: prediction latency
- Indicator: share of /predict requests completed within 100 ms
- Objective: at least 95%, measured over a rolling 5-minute window (short, for the lab demo)
- Alert: ChurnLatencySLOBreach fires when more than 5% are slower, for 1 minute
- Definition: deploy/prometheusrule.yaml

---
name: clipcost
description: Estimate AI video generation cost before spending quota, including retakes and failure rate, and plan shots from a budget.
---

# ClipCost

Before any paid/quota generation batch, estimate first:

```bash
clipcost --shots 15 --seconds 6 --rate <your-usd-per-sec> --resolution 720p --retakes 2 --success-rate 0.7 --budget 50
```

Rules: rates are editable estimates, never quote them as official provider prices; state the assumed success rate; if expected total exceeds budget, cut shots/resolution/retakes before generating, not after.

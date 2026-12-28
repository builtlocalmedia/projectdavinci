# Six hours on a power desk

Read the [opening chapter](../../courses/power-desk-six-hours/lessons/001.md). Then run `python examples/power-desk/settle.py` from the repository root using Python 3.10 or later. Only the standard library is used. The script reads [hourly.csv](hourly.csv) beside it and prints both ledgers. The default dataset is fictional. No accounts, credentials or market connections are used.

Each row covers a full hour. Scheduled and metered values are MWh. DA means day ahead, RT means real time and all prices are USD per MWh. Hub and node use identical hourly conventions. The case excludes losses, uplift, ancillary services, fees, taxes and changes in price caused by the participant. It assumes all location differences come from congestion. Actual tariffs and settlement intervals vary.

The six rows reconcile to $28,800 day ahead plus $3,158 real time. The final bill of $31,958 exceeds the perfect local schedule by $2,250 and the same actual schedule priced at the hub by $6,017. The eighth chapter shows why adding those two deviations double-counts $1,179. The next analysis should start from a declared comparison case.

# Executive memo

**To:** Regional Operations Director  
**Subject:** Where the synthetic 10-minute SLA sample breaks and what to test

**Problem.** In this four-week synthetic sample, only 77.9025% of clean orders met the inclusive 10-minute target. The decision is where to test operational changes across Mumbai and Bengaluru, not whether these figures describe actual Blinkit performance.

**Challenge.** The raw extract contained 60 exact duplicate rows, 266 blank delivery times, inconsistent cluster and category labels, 23 impossible delivery times and 42 impossible distances. We cleaned those issues before diagnosis. The three worst eligible cells were Andheri | Evening at 8.2627%, Koramangala | Evening at 30.5785%, and Whitefield | Lunch at 51.4986%. These patterns show where the promise breaks; cause unknown. The selected-cell Welch test has p = 0.0000, but selection of the worst cells makes that p-value overstate evidence. Regression is observational and cannot prove an intervention will cause savings.

**Resolution.** Test a 0.5 km radius reduction first (9,028.5037 modeled minutes saved), then evening capacity (7,017.7456), then produce-picking improvements (2,960.5123). These are estimated totals, not guarantees. The main caveat is that the radius estimate assumes a broad average distance reduction and may not be operationally feasible in every cluster. Regional Operations should partner with Workforce Planning to launch a randomized evening-capacity test by **15 January 2027**, comparing current staffing with added peak capacity and measuring the share delivered in 10 minutes or less, while monitoring safety and customer outcomes.

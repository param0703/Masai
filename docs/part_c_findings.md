# Part C recommendation

By modeled minutes saved, the ranking is shorter radius (9028.5037), evening capacity (7017.7456), then fruits and vegetables picking (2960.5123). I recommend testing evening capacity first because the worst two cells are Andheri | Evening at 8.2627% and Koramangala | Evening at 30.5785%; then improve fruits and vegetables picking, the lowest category at 62.8239%; then evaluate radius reduction because it requires a broad network change despite its largest modeled total.

The full model has R² = 0.6792; its evening coefficient is +2.7852 and riders coefficient is +0.2662. Riders and evening peak correlate at −0.9607, so the coefficients compete to explain nearly the same variation and can be misleading. The final model drops the ratio that follows demand; R² remains 0.6790 and the interpretable evening coefficient is +2.5454 minutes.

Andheri has the highest mean residual, +0.9345 minutes, above the +0.5 flag threshold. The model leaves cluster-specific slowness unexplained; it does not identify the cause.

For a randomized A/B test, randomize eligible evening orders within store and day: control uses current staffing and test adds rider capacity. Compare the share delivered in 10 minutes or less. H0: test on-time rate is no higher than control; H1: test rate is higher; use alpha = 0.05. The regression is observational, so its estimated minutes do not prove added capacity causes the improvement; congestion and dispatch differences may confound the association.

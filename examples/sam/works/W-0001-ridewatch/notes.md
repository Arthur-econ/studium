# notes (sam) — what i didnt understand, 2–9 feb 2027

written by me, no ai. after the referral.

**things i got wrong in the viva and why**

- i said the residual was "after the rolling average". wrong. the rolling average is only for the chart line. the residual is rides minus the typical day for that weekday. i never read flag_anomalies before the viva, i just knew the readme.
- i said missing days count as 0. wrong, they get skipped (`if v is not None`) and the 7 day average needs at least 4 real days. if they counted as 0 the average would drop every time the counter broke, which would be dumb.
- the 10x wednesday. i said fewer other days get flagged because "the average and spread go up". thats what happens with a normal z score using the standard deviation (masking). but the code used the MAD which basically doesnt move, AND the weekday baseline used the mean which moves a lot. so other wednesdays looked low. two different things going on, i mixed them up.
- i said "i chose MAD". i didnt. i asked "it flags way too many days, fix it" and then "make it better" and the ai switched to it. i said ok without knowing what it was. i also said with standard deviation it would flag too many, but that was backwards, it was flagging too many because the first version used a threshold of 2.

**what i did about it**

- worked out the wednesday thing on paper. 17 wednesdays with data, mean about 1076. one goes 817 → 8170, so the sum goes up 7353, divided by 17 = +432. so the mean goes to ~1509. median stays. that's exactly the gap.
- rewrote weekday_profile with the median, robust_z and flag_anomalies myself. wrote 4 tests.
- found out why 0.6745: for normal data the MAD is about 0.6745 × the standard deviation, so the number makes it comparable to a normal z score.
- looked at residuals by month. there's a trend, sept is high and dec is low. thats why the festival only got 3.6 in the old version. didnt fix it, put it in limits.
- rewrote the readme myself. took out the hidden note. that was stupid. i got it from a video about ai graders and thought it was funny. it didnt do anything anyway.

**still dont really get**

- how you'd remove the trend properly without also removing real anomalies (if i use a rolling median the festival might get eaten into the baseline? not sure)
- the svg chart code. i know it draws bars and a line and dots but i couldnt rewrite it
- when to use IQR instead of MAD

time: maybe 12 hours this week.

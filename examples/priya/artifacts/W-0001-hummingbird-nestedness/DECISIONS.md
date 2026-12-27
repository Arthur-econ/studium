# Decisions

| Date | Decision | Who | Why |
|---|---|---|---|
| 2027-05-06 | Question: nestedness of hummingbird vs insect networks, after size and sampling. Binary NODF as the metric. | Tomás (question), Priya (metric) | Tomás kept reading that "hummingbird networks are less nested" and doubted it was more than size. NODF because it is the standard and has a clean definition for ties. |
| 2027-05-08 | Visitation networks only; no pollen-load networks. | Tomás | Pollen-load data exist for almost no hummingbird networks, so mixing them would confound method with guild. |
| 2027-05-10 | Report two null models side by side: equiprobable (r00) and fixed-fixed (curveball). The fixed-fixed one is the main test. | Priya | r00 keeps only the fill, so its z-scores grow with network size and degree heterogeneity; on its own it would answer a different question. |
| 2027-05-13 | Add sampling completeness as a covariate: observed links / Chao1-estimated links. | Proposed by Tomás; estimator chosen and implemented by Priya | Hummingbird studies often watch for far more hours, so hours aren't comparable across guilds. Priya chose Chao1 on link frequencies rather than on species. |
| 2027-05-19 | Exclude networks with fewer than 4 plants or 4 animals. | Tomás (rule); Priya wanted 5 | Tiny networks give fixed-fixed nulls with almost no possible swaps (zero variance, z undefined). Settled at 4, with 5 as a sensitivity check. |
| 2027-05-24 | Binary, not weighted, nestedness in the main text. | Disagreement: Tomás wanted weighted (WNODF); settled by Priya's check | Priya found weighted NODF correlated with sampling hours (r ≈ 0.6 in the insect networks), and effort differs between guilds. Tomás accepted; weighted goes in Limitations. |
| 2027-05-27 | One seeded `random.Random` for every draw; no use of `hash()`. | Priya | Two runs must give identical files. |
| 2027-06-02 | Curveball: burn-in 10 × rows, then rows trades between draws. | Priya | A common default. Not checked for convergence (noted as a limitation). |
| 2027-06-05 | Wording: "largely a size and degree effect", not "no difference". | Tomás and Priya | The raw and r00 differences are real; what goes away is the difference given degrees. |
| 2027-06-08 | Post the note and code publicly. | Both | |

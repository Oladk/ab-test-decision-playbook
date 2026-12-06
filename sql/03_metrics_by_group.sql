-- One line per group: size, share of traffic, retention rates and engagement.
SELECT
    version,
    COUNT(*)                                            AS players,
    ROUND(COUNT(*) * 1.0 / SUM(COUNT(*)) OVER (), 4)    AS traffic_share,
    SUM(retention_1::INT)                               AS retained_d1,
    ROUND(AVG(retention_1::INT), 4)                     AS retention_d1,
    SUM(retention_7::INT)                               AS retained_d7,
    ROUND(AVG(retention_7::INT), 4)                     AS retention_d7,
    MEDIAN(sum_gamerounds)                              AS median_rounds,
    ROUND(AVG(sum_gamerounds), 1)                       AS mean_rounds
FROM players
GROUP BY version
ORDER BY version;

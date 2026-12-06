-- Retention by engagement bucket. Used only to show a common mistake:
-- sum_gamerounds is measured AFTER the change, so it is not a fair way to split the test.
SELECT
    CASE
        WHEN sum_gamerounds < 30  THEN '1) under 30 rounds'
        WHEN sum_gamerounds < 40  THEN '2) 30 to 39 rounds'
        ELSE                           '3) 40 rounds or more'
    END                                  AS rounds_bucket,
    version,
    COUNT(*)                             AS players,
    ROUND(AVG(retention_7::INT), 4)      AS retention_d7
FROM players
GROUP BY ALL
ORDER BY rounds_bucket, version;

-- Each player falls in one of four groups, depending on whether they came back on day 1 and on day 7.
-- These are outcomes, so comparing their shares between groups is fair.
SELECT
    version,
    COUNT(*)                                                         AS players,
    COUNT(*) FILTER (WHERE retention_1 AND retention_7)              AS back_d1_and_d7,
    COUNT(*) FILTER (WHERE NOT retention_1 AND retention_7)          AS back_d7_only,
    COUNT(*) FILTER (WHERE retention_1 AND NOT retention_7)          AS back_d1_only,
    COUNT(*) FILTER (WHERE NOT retention_1 AND NOT retention_7)      AS never_back
FROM players
GROUP BY version
ORDER BY version;

-- A player needs at least one round per level, so a player with fewer than 20 rounds is still below level 20.
-- For them the two versions are the same game, so a fair split gives the same share in both groups.
SELECT
    version,
    COUNT(*)                                                         AS players,
    COUNT(*) FILTER (WHERE sum_gamerounds < 20)                      AS under_20,
    COUNT(*) FILTER (WHERE sum_gamerounds < 20 AND retention_7)      AS under_20_back_d7
FROM players
GROUP BY version
ORDER BY version;

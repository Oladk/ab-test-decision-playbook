-- One row per player, as used for the player-level tests (rank test, bootstrap).
SELECT
    userid,
    version,
    sum_gamerounds,
    retention_1,
    retention_7
FROM players
ORDER BY userid;

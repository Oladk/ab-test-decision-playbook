-- Sanity checks to run before reading any result.
-- Each line returns a count of problems. Expected value is 0 unless stated otherwise.
SELECT 'rows'                               AS check_name, COUNT(*)                                         AS value FROM players
UNION ALL
SELECT 'duplicate players',                  COUNT(*) - COUNT(DISTINCT userid)                                FROM players
UNION ALL
SELECT 'unknown group label',                COUNT(*) FILTER (WHERE version NOT IN ('gate_30', 'gate_40'))    FROM players
UNION ALL
SELECT 'missing values',                     COUNT(*) FILTER (WHERE userid IS NULL OR version IS NULL
                                                                 OR sum_gamerounds IS NULL
                                                                 OR retention_1 IS NULL OR retention_7 IS NULL) FROM players
UNION ALL
SELECT 'negative game rounds',               COUNT(*) FILTER (WHERE sum_gamerounds < 0)                      FROM players
UNION ALL
SELECT 'players with 0 rounds (info)',       COUNT(*) FILTER (WHERE sum_gamerounds = 0)                      FROM players
UNION ALL
SELECT 'players above 10,000 rounds (info)', COUNT(*) FILTER (WHERE sum_gamerounds > 10000)                  FROM players;

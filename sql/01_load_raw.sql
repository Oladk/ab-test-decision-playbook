-- Load the raw export of the experiment (one row per player).
-- Types are declared explicitly so a bad file fails loudly instead of being guessed.
CREATE OR REPLACE TABLE players AS
SELECT
    userid,
    version,          -- 'gate_30' (control) or 'gate_40' (treatment)
    sum_gamerounds,   -- game rounds played during the first 14 days after install
    retention_1,      -- came back and played 1 day after install
    retention_7       -- came back and played 7 days after install
FROM read_csv(
    'data/raw/cookie_cats.csv',
    header = true,
    columns = {
        'userid': 'BIGINT',
        'version': 'VARCHAR',
        'sum_gamerounds': 'INTEGER',
        'retention_1': 'BOOLEAN',
        'retention_7': 'BOOLEAN'
    }
);

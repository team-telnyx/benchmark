# Data

The per-suite CSV files preserve request identity, timing, token, status, error, and configuration fields. Generated reasoning and answer text were removed before publication. `profile-summary.csv` contains the exact sample counts and aggregates used in the report. Request failures, including HTTP-200 streams with `ok=false`, remain present and are excluded only from latency percentiles. `http_2xx_n` and `usable_stream_n` are separate counts in the profile summary. Provider-generated request IDs were removed from error details before publication.

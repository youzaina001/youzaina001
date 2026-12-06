<p align="center">
  <a href="https://youzaina.fr">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
      <img
        alt="Yassine Ouzaina, Data Engineer in Paris: Data pipelines that fail loud, commit clean, and leave receipts."
        src="./assets/hero-light.svg"
        width="580"
      />
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://youzaina.fr">Portfolio &amp; CV</a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/youzaina001/">LinkedIn</a> &nbsp;·&nbsp;
  <a href="mailto:work@youzaina.fr">work@youzaina.fr</a>
</p>

### Selected Data Engineering systems

- **[airflow-dq-agent](https://github.com/youzaina001/airflow-dq-agent)**: Airflow 3 data-quality remediation engine. Deterministic Polars checks, allow-listed actions, HITL approval, and target-fingerprint rechecks in one `SERIALIZABLE` PostgreSQL transaction. The model never writes SQL.
- **[api-usage-streaming](https://github.com/youzaina001/api-usage-streaming)**: Kafka to PostgreSQL streaming pipeline reconciling API usage events into daily request and token totals, committing facts, outcomes, and the next offset in one transaction per batch.
- **[LedgerLens (`invoice-exception-workbench`)](https://github.com/youzaina001/invoice-exception-workbench)**: FastAPI and PostgreSQL 16 invoice triage workbench with 4 least-privilege DB roles, row-level security, transaction-scoped advisory locks, and offline evaluation replay.
- **[geocrawl](https://github.com/youzaina001/geocrawl)** ([live explorer](https://youzaina.fr/projects/geocrawl/)): Python and DuckDB crawl-freshness pipeline comparing archived web snapshots with visible-prose extraction, three-word run deduplication, and SHA-256 manifest provenance.

### Agent tooling

- **[breakwater](https://github.com/youzaina001/breakwater)**: OpenShell-on-Docker sandboxed coding agent harness setup with default-deny egress policies, pinned binaries, and isolated harness homes.
- **[workpapers](https://github.com/youzaina001/workpapers)**: Runnable Git, Bash, and Python workflow starter for phase-gated task records, verification receipts, working-tree secret scanning, and redacted SDLC method notes.

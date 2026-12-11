<p align="center">
  <a href="https://youzaina.fr">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
      <img
        alt="Yassine Ouzaina, Data Engineer in Paris. Reliable pipelines for biomedical and product data."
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

I’m a Data Engineer in Paris. I build Python and SQL pipelines and model data so teams can explore it on their own.

### Selected data engineering projects

- **[airflow-dq-agent](https://github.com/youzaina001/airflow-dq-agent)** checks warehouse data with Polars. In the [invoice example](https://youzaina.fr/#run-airflow), Airflow waits for a decision. PostgreSQL rechecks the policy and matching keys before copying rows to quarantine.
- **[api-usage-streaming](https://github.com/youzaina001/api-usage-streaming)** processes one Kafka partition. PostgreSQL commits usage, delivery outcomes and the next offset together. [Recovery tests](https://github.com/youzaina001/api-usage-streaming/blob/main/tests/integration/test_recovery.py) cover interruptions on both sides of the commit.
- **[geocrawl](https://github.com/youzaina001/geocrawl)** compares archived documentation with Python and DuckDB. [Explore 13 pages](https://youzaina.fr/projects/geocrawl/) and see why moving a passage does not make it new.
- **[LedgerLens](https://github.com/youzaina001/invoice-exception-workbench)** keeps an invoice case open until fresh checks pass on the current version. PostgreSQL separates three runtime logins from the database owner.

[Local Spark lab](https://youzaina.fr/case-studies/local-spark-skew-lab/) · I measured how manual salting and adaptive execution change a skewed join on synthetic data.

<details>
<summary>Developer tools</summary>

- [breakwater](https://github.com/youzaina001/breakwater) sets up isolated coding agent environments with Docker and OpenShell.
- [workpapers](https://github.com/youzaina001/workpapers) records development tasks and verification results using Git, Bash and Python.

</details>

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

- **[airflow-dq-agent](https://github.com/youzaina001/airflow-dq-agent)** checks warehouse data with Polars. In the [invoice example](https://youzaina.fr/#run-airflow), approval covers invoices 102 and 104. If 103 replaces 104 in the failing pair, the agent copies zero rows.
- **[api-usage-streaming](https://github.com/youzaina001/api-usage-streaming)** commits each batch and its next Kafka offset together in PostgreSQL. [Follow six deliveries](https://youzaina.fr/#run-streaming) on one partition. The [recovery tests](https://github.com/youzaina001/api-usage-streaming/blob/main/tests/integration/test_recovery.py) count three requests after either crash.
- **[geocrawl](https://github.com/youzaina001/geocrawl)** compares archived documentation with Python and DuckDB. The [crawl of 13 pages](https://youzaina.fr/#run-geopipeline) found 1,694 distinct new words. The page counts total 1,697 words because they include one passage twice.
- **[LedgerLens](https://github.com/youzaina001/invoice-exception-workbench)** separates intake, checks and audit writes across three runtime logins. [Change an invoice by one cent](https://youzaina.fr/#run-ledgerlens) and the operator needs a fresh check before closing the case.

[Local Spark lab](https://youzaina.fr/case-studies/local-spark-skew-lab/) · I measured how manual salting and adaptive execution change a skewed join on synthetic data.

<details>
<summary>Developer tools</summary>

- [breakwater](https://github.com/youzaina001/breakwater) sets up isolated coding agent environments with Docker and OpenShell.
- [workpapers](https://github.com/youzaina001/workpapers) records development tasks and verification results using Git, Bash and Python.

</details>

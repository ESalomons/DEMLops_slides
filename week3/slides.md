---
deck: DEM · Week 3 — RustFS & DVC
agenda: org=Organization | p1=Part 1 · Data storage | p2=Part 2 · Data versioning | as=Assignment
---

<!-- =====================================================================
  Week 3 slides. Build: python deck/build.py week3 --watch
  Format cheat sheet: deck/README.md
  ===================================================================== -->

---
style: green
---
::: cover
bg: pipes
kicker: Week 3
logo: bottom-left
image: assets/logo-rustfs.png

# Data Engineering<br>& MLOps

Data storage & versioning with RustFS & DVC {.lead}
:::

Notes:
[Draft] Welcome back. Last week we covered ingestion with Kafka. Today we look at storing data (RustFS) and versioning data (DVC).

---
section: org
---
## Today

::: row
::: col 3
After this lesson you can… {.kicker}

::: steps
tell **structured, semi-structured and unstructured** data apart
compare a **data warehouse**, **data lake** and **data lakehouse**
explain why **data versioning** matters for ML reproducibility
compare **duplication, metadata, Git-LFS and DVC** approaches
:::
:::
::: col 2 card flat
Agenda {.kicker}

::: agenda
:::
:::
:::

Notes:
[Draft] Read the learning goals out loud; we revisit them on the key takeaways slide at the end.

---
---
## Machine learning pipeline

![[diagrams/ml-pipeline.svg]]

Notes:
(Original notes)
Ingestion: data is processed into a format that the following components can digest
Validation focuses on checking that the statistics of the new data are as expected (e.g., the range, number of categories, and distribution of categories). If not, it should alert the data scientist in case of anomalies
Preprocessing: conversion of inputs

[Draft] Today we stay in the first box: storing and versioning the ingested data.

---
section: p1
style: green
---
::: cover
kicker: Part 1
logo: below
image: assets/logo-rustfs.png

# Data storage

Data shapes, volume and storage choices {.lead}
:::

Notes:
[Draft] Part 1 covers the shapes and sizes of data, and the three main storage architectures: warehouse, lake and lakehouse.

---
---
## Structured, semi-structured & unstructured data

![[diagrams/data-types.svg|mt-m]]

Notes:
[Draft] Three broad categories of data you will meet in real pipelines. Walk through one example in each column.

---
---
## Working with each data shape

::: cards 3 mt-l
- kicker: Structured
  ### Tables & schemas
  - MySQL tables, CSV, fixed-width files
  - Easiest to work with, but usually shaped for an **app or website** — analytics often still needs transforms
- kicker: Semi-structured
  ### Nested & flexible
  - JSON from REST APIs, JSON columns in MySQL, logs, Kafka streams
  - Attribute–value pairs; **no guarantee** every object has the same structure
- kicker: Unstructured
  ### Free text & media
  - Free text for **NLP** models
  - Images and video for **computer vision**
  - Web scraping mixes free text with semi-structured HTML markup
:::

Notes:
[Draft] Emphasise that each interface and data structure brings its own challenges and opportunities.

---
---
## Data volume

- Most organisations work with **small and large** datasets together
- Volume is a key factor at every step of designing a pipeline
- Think in terms of a **spectrum**, not a binary "big" vs "small"
- Typically at least one high-volume dataset is key to analytical needs

![[diagrams/data-volume.svg|mt-m]]

Notes:
[Draft] Remind students: high volume does not mean high value.

---
style: tint
---
## Storage choices

Storage is the foundation — different types solve different problems. {.lead}

- **Data types:** structured, semi-structured, unstructured
- **Workloads:** BI, ML, real-time analytics
- **Requirements:** performance, scalability, cost

![[diagrams/storage-overview.svg|mt-m]]

Notes:
[Draft] Introduce the three modern storage architectures we compare next.

---
---
## Data warehouse

::: row middle
::: col 3
- Central repository for **structured data** stored in tables (like a relational database)
- Optimised for **BI and analytical queries**
- Data is cleaned, validated and modelled
- Examples: **Snowflake**, **BigQuery**, **Redshift**
:::
::: col 2
![[diagrams/arch-warehouse.svg]]
:::
:::

Notes:
[Draft] Built since the late 1980s for reporting and BI dashboards.

---
---
## Data warehouse: pros & cons

::: cards 2 big mt-l
- kicker: Advantages
  class: good
  - Mature technology (decades old) that works with **SQL**
  - Reliable and consistent (**ACID** guarantees)
  - Ideal for **dashboards, KPIs and financial reporting**
- kicker: Disadvantages
  class: bad
  - Less suitable for large volumes of **raw or unstructured** data
  - Often **expensive** at large scale
  - Data modelling can be **time-consuming**
:::

Notes:
[Draft] Best when you know your questions up front and data is well structured.

---
---
## Data lake

::: row middle
::: col 3
- Stores **all types** of data: structured, semi-structured and unstructured
- Usually stored **raw** (*as-is*), on object storage such as S3 or **RustFS**
- Built for **ML, data science and exploration**
:::
::: col 2
![[diagrams/arch-lake.svg]]
:::
:::

Notes:
[Draft] A data lake lets you keep everything cheaply and decide how to structure it when you read it (schema-on-read).

---
---
## Data lake: pros & cons

::: cards 2 big mt-l
- kicker: Advantages
  class: good
  - **Extremely flexible** and quick to set up
  - **Cost-effective** for large data volumes
  - Ideal for **machine learning** and data science
  - Stores raw and historical data
- kicker: Disadvantages
  class: bad
  - Can quickly become a *"data swamp"*
  - Query performance is usually **lower** than a warehouse
  - Few built-in quality controls (no fixed rules)
:::

Notes:
[Draft] Without governance and naming conventions, a data lake quickly turns hard to search and trust.

---
---
## Data lakehouse

::: row middle
::: col 3
- Combines the advantages of a **data lake** and a **data warehouse**
- One platform for **raw** and **cleaned, structured** data
- Supports **ACID transactions** for both BI and ML workloads
- Examples: **Databricks Lakehouse**, **Snowflake Unistore**, **Delta Lake**, **Apache Hudi**
:::
::: col 2
![[diagrams/arch-lakehouse.svg]]
:::
:::

Notes:
[Draft] The transaction layer (Delta Lake, Iceberg, Hudi) brings reliability and SQL performance directly onto open object storage.

---
---
## Data lakehouse: pros & cons

::: cards 2 big mt-l
- kicker: Advantages
  class: good
  - **Consistency and ACID** guarantees on top of a data lake
  - **Low cost and high performance** (storage stays a lake)
  - Suitable for **both BI and ML**
- kicker: Disadvantages
  class: bad
  - Can be **complex** to implement correctly
  - Requires modern tooling (**Delta, Parquet, Iceberg**)
  - Less standardised than a traditional warehouse
:::

Notes:
[Draft] Great bridge for teams that need both dashboards and ML without duplicating data across two platforms.

---
style: tint
---
## When to use what?

::: cards 3 mt-l
- kicker: Data warehouse
  ### Reliability & BI
  - Financial reporting & KPI dashboards
  - High reliability and query speed
- kicker: Data lake
  ### Flexibility & ML
  - ML, exploration & raw data collection
  - Virtually unlimited scalability
- kicker: Data lakehouse
  ### One platform
  - Both BI and ML workloads
  - Flexibility + performance together
:::

Notes:
[Draft] In today's assignment Part 1 you set up RustFS, an S3-compatible object store — the building block behind a data lake.

---
section: p2
style: green
---
::: cover
kicker: Part 2
logo: below
image: assets/logo-dvc.png

# Data versioning

Tracking datasets alongside code and models {.lead}
:::

Notes:
[Draft] Part 2: why tracking code in Git is not enough for ML, and how tools like DVC solve data versioning.

---
---
## What is data versioning?

- Keeping track of **changes made to a dataset** over time
- Every version is saved and can be **accessed at any time**, even after later updates
- Plays a central role in **machine learning, data analytics and MLOps**
- Implemented through version control systems that store data and manage creating, updating and deleting versions

Notes:
[Draft] Just like Git lets you roll back code to last Tuesday, data versioning lets you roll back your training dataset to the exact snapshot used in an earlier run.

---
---
## Why is data versioning important?

::: row middle
::: col 2
- **Collaboration:** multiple people work on the same dataset without overwriting each other's changes
- **Data quality:** compare versions over time to spot errors and inconsistencies
- **Traceability:** clear audit trail of *who* changed *what* and *when* (compliance)
- **Reproducibility:** re-run ML experiments on the exact same data
:::
::: col 3
![[diagrams/versioning-pillars.svg]]
:::
:::

Notes:
[Draft] Click 1: Experiment 1 links code 1.1, data 2.0 and model 1.0. Click 2: Experiment 2 links code 3.0, data 3.0 and model 2.0. Without data versioning you lose half the story.

---
---
## How is data versioning implemented?

From simple manual copies to dedicated ML tooling: {.lead}

::: steps
**Manual versioning** — ad-hoc copies named `data_final_v2.csv`
**Full duplication** — save a complete copy for every snapshot
**Metadata** — track row validity inside a table (`valid_from` / `valid_to`)
**Version control systems** — Git and **Git-LFS**
**Data versioning tools** — e.g. **DVC**, lakeFS, Delta Lake
:::

Notes:
[Draft] Each step trades simplicity for better storage efficiency and scalability.

---
---
## Full duplication

::: row middle
::: col 2
- Save a **full copy** under a new location for every version
- Works for **smaller datasets** (e.g. daily snapshots)
- **Space inefficient**
- **Error-prone** in real-life scenarios

Source: [lakefs.io/blog/data-versioning](https://lakefs.io/blog/data-versioning/) {.caption .mt-m}
:::
::: col 3
![[diagrams/full-duplication.svg]]
:::
:::

Notes:
[Draft] If only one cell changes in a 100 GB dataset, full duplication still stores another 100 GB copy.

---
---
## Metadata-based versioning

::: row middle
::: col 2
- Built for **tabular data**
- More space efficient — an **incremental** approach
- Two columns: `valid_from` and `valid_to`
- Updating a row appends a new record and closes `valid_to`
- Used in **SQL Server** and **dbt snapshots**

Source: [lakefs.io/blog/data-versioning](https://lakefs.io/blog/data-versioning/) {.caption .mt-m}
:::
::: col 3
![[diagrams/metadata-versioning.svg]]
:::
:::

Notes:
[Draft] Walk through the SQL query: filtering on 2021-10-17 returns only the "shipped" row.

---
---
## Version control systems (Git-LFS)

::: row middle
::: col 2
- Similar to software engineering version control
- Plain **Git** works well for **small text files**
- For **large binary files**, use **Git Large File Storage** (`git-lfs`)
- Git stores a tiny **pointer**; the large file lives on the LFS store
:::
::: col 3
![[diagrams/git-lfs.svg]]
:::
:::

Notes:
[Draft] Without LFS, cloning a repo with large datasets or models quickly becomes painfully slow.

---
---
## Advanced data versioning

::: row middle
::: col 2
- Useful when versioning is a **priority**
- **Minimal storage footprint**
- Easy to switch between dataset versions (like Git branches)
- **Scalable** and works across multiple data formats
- Popular tools **extend Git** to version data (e.g. **DVC**)
:::
::: col 3
![[diagrams/dvc-flow.svg]]
:::
:::

Notes:
[Draft] DVC keeps code and tiny `.dvc` pointer files (with content hashes) in Git, while pushing the actual heavy data files to object storage such as S3 or RustFS.

---
---
## Data version control tools

| Tool | Open source | License | Since | Format agnostic | Storage agnostic | Simple | Big data |
|---|---|---|---|---|---|---|---|
| **DagsHub DDA** | Yes | MIT | 2022 | Yes | Yes | Yes | Yes |
| **DVC** | Yes | Apache 2.0 | 2017 | Yes | Yes | Yes | No |
| **dolt** | Yes | Apache 2.0 | 2018 | No | Yes | No | No |
| **Git-LFS** | Yes | MIT | 2017 | Yes | No | No | No |
| **lakeFS** | Yes | Apache 2.0 | 2020 | Yes | Yes | No | Yes |
| **neptune.ai** | Partial | Non-std | 2017 | Yes | Yes | No | Yes |
| **Pachyderm** | Partial | Non-std | 2014 | Yes | Yes | No | Yes |
| **Delta Lake** | Yes | Apache 2.0 | 2019 | No | No | No | Yes |

Source: [dagshub.com](https://dagshub.com/blog/best-data-version-control-tools/) {.caption .mt-s}

Notes:
[Draft] Redrawn from the 2023 DagsHub comparison chart. We use DVC in this course because it is open source, format- and storage-agnostic, and simple to learn alongside Git.

---
style: tint
---
Quick check {.kicker}

## Test yourself

::: cards 3 quiz
- num: 1
  answer: → Data lake
  You need to store **raw images, logs and JSON** cheaply for ML training. Which architecture fits best?
- num: 2
  answer: → Data lakehouse
  You want **ACID transactions** and BI performance *without* giving up open lake storage. What is that called?
- num: 3
  answer: → Pointer file in Git
  Why does **DVC** keep your Git repository small even when your dataset is 5 GB?
:::

Notes:
[Draft] Give students one minute in pairs, then reveal one answer per click.
1: Data lake — built for raw structured, semi-structured and unstructured data at low cost.
2: Data lakehouse — adds a structured transaction layer (Delta, Iceberg, Hudi) on top of a lake.
3: Only a tiny `.dvc` pointer file (with a hash) is committed to Git; the actual data lives on remote storage like RustFS or S3.

---
---
## Key takeaways

::: steps 2
Data comes in three shapes: **structured, semi-structured and unstructured**
**Data volume** is a spectrum — and high volume does not mean high value
**Warehouses** excel at BI, **lakes** at ML & raw data, **lakehouses** combine both
**Data versioning** enables collaboration, quality checks, traceability and reproducibility
**Full duplication** wastes space; **metadata** versions tabular rows incrementally
**DVC** keeps small pointers in Git and large datasets in object storage (**RustFS / S3**)
:::

Notes:
[Draft] Circle back to the four learning goals from slide 2.

---
---
## Further reading

::: cards 3 mt-l
- kicker: Blog
  ### [Data versioning explained](https://lakefs.io/blog/data-versioning/)
  Full duplication, metadata and modern approaches {.small}
- kicker: Comparison
  ### [Best data version control tools](https://dagshub.com/blog/best-data-version-control-tools/)
  Overview of DVC, lakeFS, Delta Lake and more {.small}
- kicker: Docs
  ### [Getting started with DVC](https://dvc.org/doc)
  Official guides and command reference {.small}
:::

Notes:
[Draft] All three links come from the original Reading material slide.

---
section: as
---
## Today's assignment

::: cards 2 big mt-l
- kicker: Assignment · Part 1
  logo: assets/logo-rustfs.png
  class: outline
  ### Data storage with RustFS
  S3-compatible object storage
- kicker: Assignment · Part 2 / 3
  logo: assets/logo-dvc.png
  class: outline
  ### Data versioning with DVC
  Using RustFS as your DVC remote
:::

Full instructions on **Brightspace**. {.lead .mt-l}

Notes:
[Draft] Part 1 sets up RustFS (S3-compatible). Parts 2 and 3 connect DVC to RustFS to version datasets. Add deadline and sign-off details once known.

---
style: green
---
::: cover
logo: top-right

# Questions? {.huge}

::: box next-week
Next week {.kicker}

Apache Spark: distributed data processing
:::
:::

Notes:
[Draft] Questions. Next week: processing large datasets with Apache Spark.

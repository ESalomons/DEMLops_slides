---
deck: DEM · Week 1 — Intro & Airflow
agenda: org=Organization | p1=Part 1 · Data & MLOps | p2=Part 2 · Airflow | as=Assignments
---

<!-- =====================================================================
  Week 1 slides. Build: python deck/build.py week1 --watch
  Format cheat sheet: deck/README.md
  ===================================================================== -->

---
style: green
---
::: cover
bg: pipes
kicker: Week 1
logo: bottom-left

# Data Engineering<br>& MLOps

Introduction & Apache Airflow {.lead}
:::

Notes:
[Draft] Welcome. This course: how data gets from source systems to ML models in production, and how to automate that. Today: the big picture, then our first tool, Apache Airflow.

---
section: org
---
## Today

::: row
::: col 3
After this lesson you can… {.kicker}

::: steps
explain what a **data pipeline** is and why we need one
recognise **ETL, ELT and EtLT** patterns
explain why Airflow models pipelines as a **DAG**
read, write and run a **simple DAG** in Airflow
:::
:::
::: col 2 card flat
Agenda {.kicker}

::: agenda
:::
:::
:::

Notes:
[Draft] Read the goals out loud; we come back to them on the recap slide at the end. The bar at the bottom of every slide shows where we are.

---
## Organization

::: cards 1 1 1 1 1 2 tight
- kicker: Week 1
  class: inv
  ### Airflow
  Homework · sign-off {.small}
- kicker: Week 2
  ### Kafka
  Homework · sign-off {.small}
- kicker: Week 3
  class: flat
  ### RustFS & DVC
  No sign-off needed {.small}
- kicker: Week 4
  ### Spark
  Homework · sign-off {.small}
- kicker: Week 5
  ### MLflow
  Homework · sign-off {.small}
- kicker: Weeks 6 – 7
  class: brand
  ### Large assignment
  In duos {.small}
:::

::: row mt-l
::: col
### 4 homework assignments

- Individual, signed off during class
- Week 3 doesn't need to be signed off
- Precondition for your grade
:::
::: col
### 1 large assignment

- Work in duos
- **Start early: start this week** <span class="muted">(see final slide)</span>
:::
:::

Notes:
[Draft] Five weeks with a tool each, then two weeks for the large assignment. Homework is a precondition for the grade. Week 3 needs no sign-off. Emphasise: start the final assignment this week.

---
section: p1
style: green
---
::: cover
kicker: Part 1
logo: below

# Introduction to MLOps

From raw data to models in production {.lead}
:::

Notes:
[Draft] Part 1: the big picture before we touch any tool.

---
---
::: row middle full
::: col
Why we're here {.kicker}

# No data,<br>no honey

Every dashboard, insight and ML model starts with data that someone first had to collect, move and clean. {.lead}
:::
::: col
![Oil pump extracting binary data from the ground](assets/data-oil.png)
:::
:::

Notes:
[Draft] Data is the raw material. Ask: where does the data for the apps you use every day come from?

---
---
## But how is raw data generated?

Online Transactional Processing (**OLTP**) systems record every transaction, and they are everywhere. {.lead}

::: cards 5 mt-l
- icon: bank
  ### ATMs & online banking
- icon: card
  ### Card payments
  online and in-store
- icon: cart
  ### Order entry
  retail and back-office
- icon: ticket
  ### Online bookings
  tickets, reservations
- icon: file
  ### Record keeping
  health records, inventory, claims, tickets…
:::

→ Data is produced *continuously*, in many different systems. {.mid .mt-l}

Notes:
[Draft] OLTP = systems that handle many small transactions in real time. They are optimised for writing, not for analysis. That's why we need to move the data elsewhere.

---
style: tint
---
## Data stakeholders

::: cards 4
- kicker: That's you
  class: inv
  ### Data Engineer
  Builds the infrastructure to collect, store and process data at scale
- ### ML Engineer
  Builds and runs the systems that train and serve models
- ### Data Scientist
  Advanced analytics, ML and predictive modeling
- ### Data Architect
  Designs the systems and tools everyone else uses
- ### Data Analyst
  Bridge between raw data and business decisions
- ### Business Analyst
  Connects data to actionable business insight
- ### BI Analyst
  Reports and dashboards for better decisions
- class: brand center
  So they all need… {.small}
  ### a common platform
:::

Notes:
(Original notes)
Data Scientist: leverage advanced analytics, machine learning and predictive modeling to solve complex problems and drive innovation.
Data Analyst: the bridge between raw data and business decision-making. Interpret data to answer specific questions, identify trends and create reports.
Data Engineer: build and maintain the infrastructure to collect, store and process data at scale. Ensure data is accessible, reliable and optimized for analysis.
Data Architect: develops the systems and tools that data scientists, analysts, ML engineers and AI experts use.
Machine Learning Engineer: experienced programmer focused on creating AI systems and designing algorithms for predictive analysis.
Business Analyst: shows how data can be connected to actionable business insights.
BI Analyst: helps a company make better decisions by leveraging data.

---
---
## Analytics platform

![[diagrams/analytics-platform.svg]]

Notes:
[Draft] Many sources go in, many uses come out. The platform in the middle is what data engineers build.

---
style: green
---
::: cover
How do we realise an analytics platform? {.lead}

# Data *Pipelines* {.frag .huge}
:::

Notes:
[Draft] Ask the room first, then click to reveal.

---
---
## A bit about data pipelines (DPs)

::: row middle
::: col
- DPs are fundamental to dashboards, ML models and valuable insights
- Like crude oil or raw diamonds, the value of data lies in its *potential*
- DPs help realise this potential by
    - moving raw data from many different sources
    - cleaning and processing it effectively and efficiently
:::
::: col
![[diagrams/raw-to-value.svg]]
:::
:::

Notes:
[Draft] Raw data has potential value, like a rough diamond. The pipeline does the moving and polishing.

---
style: tint
---
Formal definition {.kicker}

## Data pipelines are a set of processes that *move* and *transform* data from various sources to a destination where new value can be derived. {.statement}

Example processes {.muted .small}

::: chips white
- Cleaning
- Structuring
- Normalising
- Combining
- Aggregating
- Anonymising
- Securing
- …and many more {.ghost}
:::

Notes:
[Draft] Key words: move and transform. Everything in the list below is a transform step.

---
---
## Grouping the set of data processes

::: cards 3
- letter: E
  class: flat
  ### Extract
  Gather data from the sources of interest and prepare it for the load or transform step
- letter: T
  class: inv
  ### Transform
  Combine and format raw data, getting it ready for analysts, visualisations, insights and data scientists
- letter: L
  class: flat
  ### Load
  Push the data into the analytics platform, for example a data warehouse
:::

::: cards 3 plain mini frag
- kicker: Weather example
  Fetch the forecast from a weather API
- kicker: Weather example
  Convert °F → °C, keep only next week
- kicker: Weather example
  Push the rows to the dashboard
:::

Notes:
[Draft] Introduce the running example: a weather dashboard. We'll build exactly this pipeline in Airflow in Part 2.

---
---
## Common data pipeline patterns

::: row
::: col
Designing a DP is always a new challenge: pipelines are built with different goals and constraints.

::: chips stack
- ? Should data be processed in real time?
- ? Can the data be updated daily?
- ? Dashboards, or input to an ML model?
:::
:::
::: col
::: patterns
E [T] L   | **ETL**  | transform before loading
E L [T]   | **ELT**  | load raw, transform in the platform
E t L [T] | **EtLT** | light clean-up first, heavy transform later
:::
:::
:::

Notes:
[Draft] The order of the letters is the design choice. Lowercase t in EtLT = a small, light transform (e.g. remove duplicates, mask personal data) before loading.

---
style: tint
---
Quick check {.kicker}

## ETL, ELT or EtLT?

::: cards 3 quiz
- num: 1
  answer: → ELT
  Sensor data is copied **raw** into a data lake. Analysts write SQL on it **later**, inside the platform.
- num: 2
  answer: → ETL
  Customer data must be **anonymised and aggregated before** it is allowed into the warehouse.
- num: 3
  answer: → EtLT
  On ingest, **duplicates are removed** and e-mail addresses masked. Business logic is applied **later** in the warehouse.
:::

Notes:
[Draft] Give students 1 minute in pairs, then reveal one answer per click. 1 = ELT, 2 = ETL, 3 = EtLT.

---
---
## Data ingestion

The combination of **Extract** and **Load**. {.lead}

![[diagrams/ingestion.svg|w-80 mt-m]]

Notes:
[Draft] Ingestion = getting data in: extract + load. In week 2 we do ingestion with Kafka.

---
---
::: row middle full
::: col
Methodology {.kicker}

## CRISP-DM

**CR**oss **I**ndustry **S**tandard **P**rocess for **D**ata **M**ining

A common methodology for data mining, analytics and data science projects. Iterative: you loop back whenever you learn something new. {.muted .mt-m}
:::
::: col
![[diagrams/crisp-dm.svg]]
:::
:::

Notes:
[Draft] CRISP-DM is the classic data-science loop. MLOps is about automating the loop, so it can run again and again without manual work.

---
---
## Machine learning pipeline

![[diagrams/ml-pipeline.svg]]

Notes:
(Original notes)
Ingestion: data is processed into a format that the following components can digest.
Validation: check that the statistics of the new data are as expected (range, number of categories, distribution of categories). If not, alert the data scientist about anomalies.
Preprocessing: conversion of inputs.

---
---
## Automation is key for the ML pipeline

::: row
::: col
- In real-world applications you want to **retrain models frequently**
- Otherwise accuracy drops: new data drifts away from the training data
- With a manual pipeline (manual validation, manual analysis of new data and models), data scientists and ML engineers have no time left to build new models
:::
::: col
::: box card chart
![[diagrams/retraining-chart.svg]]

Illustrative sketch, not measured data {.muted .caption}
:::
:::
:::

Notes:
[Draft] The chart is a sketch, not real data: accuracy drops as the world changes (data drift). Frequent automatic retraining keeps it high. Doing this by hand doesn't scale.

---
style: tint
---
## Our tooling for this course

::: cards 3
- logo: assets/logo-kafka.png
  kicker: Week 2
  ### Kafka
  Ingestion
- logo: assets/logo-rustfs.png
  kicker: Week 3
  ### RustFS
  S3-compatible storage
- logo: assets/logo-dvc.png
  kicker: Week 3
  ### DVC
  Versioning
- logo: assets/logo-spark.png
  kicker: Week 4
  ### Spark
  Pre-processing, training
- logo: assets/logo-mlflow.png
  kicker: Week 5
  ### MLflow
  Model tuning & analysis
- logo: assets/logo-airflow.png
  kicker: Week 1 · today
  class: outline
  ### Airflow
  Orchestration
:::

Notes:
[Draft] One tool per week, each covering a part of the ML pipeline. Airflow comes first because it orchestrates all the others.

---
section: p2
style: green
---
::: cover
kicker: Part 2
logo: below
image: assets/logo-airflow.png

# Orchestration with<br>Apache Airflow {.size-m}
:::

Notes:
[Draft] Part 2: Airflow. Concepts first, then code, then the live demo.

---
---
## Who runs all these steps?

::: box relative
![[diagrams/ml-pipeline.svg]]

::: callout
![Airflow](assets/logo-airflow.png) orchestrates every step
:::
:::

Notes:
[Draft] Same pipeline as before. Ask: who starts each step, at what time, and what happens if one fails? Click: that's Airflow's job.

---
---
## What is Apache Airflow?

::: row middle
::: col
- A batch-oriented framework for building **scheduled pipelines in Python**
- Provides building blocks to combine many different data technologies
- Think of it as a **spider in its web**: in the middle of your data processes, coordinating work across distributed systems

::: box card inv mt-m
Not a <s>processing tool</s>, but a **pipeline orchestration platform**
:::
:::
::: col
![[diagrams/airflow-web.svg]]
:::
:::

Notes:
[Draft] Important misconception: Airflow does not process big data itself. It tells other systems (Spark, Kafka, databases) what to do and when.

---
style: tint
---
## What's inside Airflow?

![[diagrams/architecture.svg]]

Notes:
[Draft] Walk through what happens when you save a DAG file:
1. The DAG processor parses files in the dags/ folder.
2. It stores the DAG structure in the metadata database; the scheduler decides which tasks are ready to run.
3. The executor hands ready tasks to workers, which run your Python code.
4. The API server serves the web UI and is how workers report task state back (Airflow 3).
In the assignment, docker compose starts all of these for you.

---
style: tint
---
Back to our running example {.kicker}

## A weather dashboard

::: flow
note: What will the weather be like next week?
sun Weather API -> dashboard Dashboard
:::

::: cards 3
- kicker: Step 1 · E
  frag: yes
  ### Fetch
  Get weather forecast data from a weather API
- kicker: Step 2 · T
  frag: yes
  ### Clean
  Transform the data so it suits our purpose, e.g. Fahrenheit → Celsius
- kicker: Step 3 · L
  frag: yes
  ### Push
  Send the transformed data to the weather dashboard
:::

Notes:
[Draft] This is the same weather example from the ETL slide in Part 1: fetch = extract, clean = transform, push = load.

---
---
## Data pipelines as graphs

::: row
::: col
Goal: make the dependencies between tasks **explicit** by drawing the pipeline as a graph.

- **Tasks** are the *nodes*
- **Dependencies** are *directed edges* between nodes
- The edge direction is the direction of the dependency
:::
::: col
::: box card flat roomy
![[diagrams/graph-edge.svg]]

A → B: **A must complete before B can start** {.mid .mt-s}
:::
:::
:::

Notes:
[Draft] An arrow from A to B means: B depends on A. B can only start after A has succeeded.

---
---
## Our weather example as a graph

::: dag-run
tasks: Fetch weather forecast, Clean forecast data, Push data to dashboard
seq: qqq,rqq,sqq,srq,ssq,ssr,sss,sss
:::

::: row mt-xl
::: col card flat
Clean runs after Fetch is complete; Push runs after Clean.
:::
::: col card inv frag
The graph is **directed** and also **acyclic**: no loops or cycles.<br>Hence: <b>D</b>irected <b>A</b>cyclic <b>G</b>raph = **DAG**
:::
:::

Notes:
[Draft] Watch the animation: each task waits until the one before it succeeds. The colours are the same as in the Airflow UI.

---
---
## Why must the graph be acyclic?

::: cards 2
- kicker: ✓ DAG
  class: good
  ### Directed acyclic graph

  ![[diagrams/acyclic-dag.svg]]

  Every task can eventually run.
- kicker: ✕ Cycle
  class: bad
  ### Directed cyclic graph

  ![[diagrams/cyclic-graph.svg]]

  Task 2 waits for Task 3, which waits for Task 2. <b class="coral">Task 2 never runs.</b>
:::

Notes:
[Draft] With a cycle, Task 2 waits for Task 3 and Task 3 waits for Task 2: a deadlock. Airflow refuses to load a DAG file that contains a cycle.

---
style: tint
---
Quick check {.kicker}

## Is this a valid DAG?

::: cards 3
- kicker: Graph A
  verdict: ok
  answer: **Valid.** Branches may split and join again.

  ![[diagrams/quiz-graph-a.svg]]
- kicker: Graph B
  verdict: no
  answer: **Not valid.** a → b → c → a is a cycle.

  ![[diagrams/quiz-graph-b.svg]]
- kicker: Graph C
  verdict: ok
  answer: **Valid.** A DAG doesn't have to be connected.

  ![[diagrams/quiz-graph-c.svg]]
:::

Notes:
[Draft] Let students vote (hands up) per graph before each click. Graph C surprises people: a DAG doesn't have to be connected.

---
style: tint
---
Quick check {.kicker}

## Which tasks can run at the same time?

::: box card
![[diagrams/parallel-tasks.svg]]
:::

① **extract_weather** and **extract_sales**: no arrow between them, so both can start right away {.frag .mid .mt-s data-hl=".pa"}

② **report** and **deploy**: both only wait for train {.frag .mid data-hl=".pb"}

③ **join** waits for <i>both</i> extracts (fan-in); **train** fans out to two tasks {.frag .mid}

Notes:
[Draft] Tasks without a path between them can run in parallel. join waits for both extracts (fan-in). After train, report and deploy can run at the same time (fan-out).

---
---
## From graph to code {.tight}

::: code-graph
title: DAG · weather_dashboard
nodes: fetch_forecast, clean_forecast, push_to_dashboard
note: Tasks that don't pass data? Set the order yourself:<br>`fetch >> clean >> push`

```python
# @step dag
import requests
from datetime import datetime
from airflow.sdk import dag, task

@dag(schedule="@daily", start_date=datetime(2026, 1, 1), catchup=False)
def weather_dashboard():
# @step fetch_forecast
    @task
    def fetch_forecast() -> dict:
        return requests.get(FORECAST_URL).json()
# @step clean_forecast
    @task
    def clean_forecast(raw: dict) -> list:
        return [to_celsius(day) for day in raw["daily"]]
# @step push_to_dashboard
    @task
    def push_to_dashboard(rows: list) -> None:
        upload_rows(rows)
# @step edges

    # passing data between tasks creates the edges
    push_to_dashboard(clean_forecast(fetch_forecast()))
# @step dag

weather_dashboard()
```
:::

Notes:
[Draft] Step through the code; each click lights up the matching node.
@dag turns a function into a DAG; @task turns a function into a task.
Passing the output of one task into the next creates the dependency: no >> needed.
If tasks don't pass data, you write the order yourself: fetch >> clean >> push.
FORECAST_URL, to_celsius and upload_rows are helpers left out to keep the slide short.

---
---
## When a task fails

::: dag-run
tasks: fetch_forecast, clean_forecast, push_to_dashboard
seq: qqq,rqq,sqq,srq,stq,srq,sfu,sfu,sfu
ms: 1700
captions: A new run starts: all tasks are queued|fetch_forecast is running|fetch_forecast succeeded|clean_forecast is running|clean_forecast fails → up_for_retry (retries=1)|The retry: clean_forecast runs again|Fails again → failed. push_to_dashboard can never run: upstream_failed|Fix the bug, then clear the failed task in the UI to re-run it|Fix the bug, then clear the failed task in the UI to re-run it
:::

::: row middle mt-m
```python
@task(retries=1, retry_delay=timedelta(minutes=5))
def clean_forecast(raw: dict) -> list: ...
```

::: legend all col
:::
:::

Notes:
[Draft] Watch the run: clean fails, Airflow retries it once (up_for_retry), it fails again and becomes failed. push can never run, so it becomes upstream_failed (orange). You will see exactly these colours in the demo. After fixing the bug, clear the failed task in the UI to re-run it and everything after it.

---
---
## Scheduling: when does a DAG run?

::: cron 0 0 * * *
= every day at *00:00*
:::

::: row mt-m
::: col card flat side frag
Presets & examples {.kicker}

| Schedule | Cron |
|---|---|
| @hourly | `0 * * * *` |
| @daily | `0 0 * * *` |
| @weekly | `0 0 * * 0` |
| every 15 min | `*/15 * * * *` |
| weekdays 07:30 | `30 7 * * 1-5` |
:::
::: col card frag
start_date & catchup {.kicker}

![[diagrams/catchup.svg|mt-s]]
:::
:::

Notes:
[Draft] Cron has five fields: minute, hour, day of month, month, day of week. * means 'every'. 0 0 * * * = minute 0 of hour 0, every day = midnight. Airflow also has presets like @daily.
catchup: if start_date is in the past, catchup=True creates runs for all missed periods (a backfill); catchup=False (the default in Airflow 3) skips them.

---
---
## Airflow demo: from mental model to tasks {.tight}

John wants a notification with pictures of every upcoming rocket launch. {.lead .mid}

![[diagrams/rocket-model.svg]]

Notes:
[Draft] The demo DAG: John wants a notification with pictures of every upcoming rocket launch.
First the mental model (what would John do by hand?). Click: group the steps into tasks. Click: these become the three Airflow tasks download_launches → get_pictures → notify.

---
style: tint
---
## Airflow demo: the DAGs overview {.tight}

::: screenshot
src: assets/airflow-ui-dags.png
url: localhost:8080/dags
alt: Airflow UI listing DAGs example_astronauts and rocket_launch_data_pipeline

1. 25.7% 20.7% 420x44 | Filter DAGs by the state of their last run
2. 10.7% 64.5% 80x40 | Schedule as a cron expression: `0 0 * * *` = daily at midnight
3. 87.6% 52.2% 80x40 | Pause/unpause toggle, and ▶ to trigger a run by hand
4. 96% 62% 46x76 | Recent runs: one bar per run, coloured by state
:::

Notes:
[Draft] Switch to the live Airflow UI at localhost:8080 if you can; otherwise use the screenshot. Click through the four numbered parts.

---
style: tint
---
## DAG in action {.tight}

::: screenshot
src: assets/airflow-ui-dag-run.png
url: localhost:8080/dags/rocket_launch_data_pipeline
alt: Airflow DAG run overview with task grid and failed runs

1. 16.1% 26.5% 190x136 | Grid: rows are tasks, columns are DAG runs
2. 13.4% 31.5% 30x28 | A <b class="t-failed">failed</b> task
3. 13.4% 35.8% 30x52 | <b class="t-upstream">upstream_failed</b>: these tasks could not run because of that failure
4. 95.5% 4.7% 96x36 | Trigger a new run
5. 54.4% 47.5% 570x50 | Failed tasks and runs at a glance; the logs are just below
:::

Notes:
(Original notes) Let op failed tasks: bij de 2e run kunnen get en notify niet uitgevoerd worden.
Bij de voorlaatste kan notify niet worden uitgevoerd vanwege een fout in de voorafgaande taak.

---
---
## Key takeaways

::: steps 2
A data pipeline **moves and transforms** data from sources to where it creates value
**ETL, ELT, EtLT**: the order of the steps is a design choice
ML pipelines must be **automated** to keep models accurate
Airflow **orchestrates**; it does not process the data itself
A pipeline is a **DAG**: tasks + dependencies, no cycles
In code: `@dag`, `@task`, a **schedule**, and **retries** for when things fail
:::

Notes:
[Draft] Go back to the learning goals: can everyone do these now? Ask one or two students to explain a point in their own words.

---
section: as
---
## Today's assignment

::: cards 2 big mt-l
- art: dice
  kicker: Part 1
  ### Dice game in Airflow
- art: quake
  kicker: Part 2
  ### Monitor earthquakes
:::

Full instructions on **Brightspace**. {.lead .mt-l}

Notes:
[Draft] Add deadline and sign-off details here once known.

---
style: green
---
Weeks 6 – 7 · in duos {.kicker}

## Final assignment: build an ML pipeline

![[diagrams/final-pipeline.svg]]

::: row middle mt-m
::: col
- At least **2 different data sources**, including a stream
- Ingestion with Kafka, orchestration with Airflow, etc.
- Choose or create your own data sources
:::
::: box sticker
Start early!
:::
:::

Notes:
[Draft] The diagram is one possible architecture, not a requirement. Add deadlines and hand-in details here once known.

---
style: green
---
::: cover
logo: top-right

# Questions? {.huge}

::: box next-week
Next week {.kicker}

Kafka: ingesting (streaming) data
:::
:::

Notes:
[Draft] Questions. Next week: Kafka for ingestion, including streaming data for the final assignment.

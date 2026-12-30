---
deck: DEM · Week 4 — Apache Spark
agenda: org=Organization | p1=Part 1 · Distributed computing | p2=Part 2 · Spark SQL & DataFrames | p3=Part 3 · Structured Streaming | as=Assignment
---

<!-- =====================================================================
  Week 4 slides. Build: python deck/build.py week4 --watch
  Format cheat sheet: deck/README.md
  ===================================================================== -->

---
style: green
---
::: cover
bg: pipes
kicker: Week 4
logo: bottom-left
image: assets/logo-spark.png

# Data Engineering<br>& MLOps

Distributed processing with Apache Spark {.lead}
:::

Notes:
[Draft] Welcome back. Last week we covered storage (RustFS) and versioning (DVC). Today we process data at scale with Apache Spark — both batch and streaming.

---
section: org
---
## Today

::: row
::: col 3
After this lesson you can… {.kicker}

::: steps
explain **batch vs stream** processing and why we distribute work
describe **HDFS** and Spark's **driver, cluster manager and executor** architecture
query, aggregate and join data with **Spark SQL** and the **DataFrame API**
explain **unbounded tables, output modes, windows and watermarks**
:::
:::
::: col 2 card flat
Agenda {.kicker}

::: agenda
:::
:::
:::

Notes:
[Draft] Read the goals out loud; we revisit them on the takeaways slide at the end.

---
---
## Machine learning pipeline

![[diagrams/ml-pipeline.svg]]

Notes:
[Draft] Today we focus on distributed data processing — powering validation, preprocessing and feature engineering at scale.

---
section: p1
style: green
---
::: cover
kicker: Part 1
logo: below
image: assets/logo-spark.png

# Distributed computing

From Hadoop & HDFS to Apache Spark {.lead}
:::

Notes:
[Draft] Part 1: why a single machine isn't enough, how Hadoop/HDFS started it, and what Spark improves.

---
---
## The 5 Vs of big data

![[diagrams/five-vs.svg|mt-l]]

Notes:
[Draft] Having big data is of no use unless we can turn it into value.

---
---
## Approaches to processing data

::: cards 2 big mt-l
- kicker: Batch processing
  ### All at once
  All data is stored in a big data store; we process the **whole dataset at once**.
- kicker: Stream processing
  ### Continuously
  We process data **continuously** as it arrives at our system.
:::

::: box card flat mt-m
How to distribute the workload? {.kicker}

- **Concurrency:** divide the *data* into smaller parts and apply the same algorithm to all parts
- **Parallelism:** divide the *problem* into smaller parts and run it on a cluster of computers
:::

Notes:
[Draft] Batch works great for historical reports; streaming is needed when you must react quickly to fresh events.

---
---
## Processing big data with Hadoop

**Hadoop** is an open-source framework for writing and running distributed applications on clusters of **commodity hardware**. {.lead}

::: row middle mt-m
::: col 3
- **History:** Google (2004) → Apache & Yahoo (2009)
- Created by **Doug Cutting**, named after his son's yellow elephant toy

::: cards 2 tight mt-m
- kicker: Storage
  ### HDFS
  Distributed file system
- kicker: Computation
  ### MapReduce
  Execution engine
:::
:::
::: col 2
<img src="assets/hadoop-elephant.jpg" alt="Hadoop yellow elephant" style="max-height:360px;max-width:100%;width:auto;display:block;margin:0 auto">
:::
:::

Notes:
[Draft] Hadoop paired distributed storage (HDFS) with distributed batch computation (MapReduce). Spark later replaced MapReduce for most workloads with faster in-memory execution.

---
---
## Storage: HDFS block replication

::: row middle
::: col 2
- **Large:** thousands of servers, each storing part of the file system
- **Replication:** every block is replicated (default **3×**)
- **Failure is the norm:** fast, automatic recovery is a core goal
- **Default block size:** 64 MB
:::
::: col 3
![[diagrams/hdfs-blocks.svg]]
:::
:::

Notes:
[Draft] The Namenode keeps metadata (which blocks belong to which file and where they live). Datanodes store the actual replicated 64 MB blocks.

---
---
## What is Apache Spark?

::: row middle
::: col 3
- Cluster computing platform designed to be **fast** and **general-purpose**
- Main feature: **in-memory cluster computing**, dramatically increasing application speed
- Replaces slow disk-heavy MapReduce steps with memory-backed execution
:::
::: col 2 card flat
![Spark](assets/logo-spark.png)
:::
:::

Notes:
[Draft] Spark runs on top of existing storage (HDFS, S3, RustFS, JDBC, Kafka) and unifies batch, SQL, streaming and ML.

---
---
## Spark architecture

![[diagrams/spark-arch.svg|mt-m]]

Notes:
(Original notes)
Driver Program: runs the main() function of the application and creates the SparkContext object, coordinating the Spark applications as independent sets of processes on a cluster. It connects to a cluster manager, acquires executors on worker nodes, sends application code (JAR or Python files) to executors, and sends tasks for them to run.
Cluster Manager: allocates resources across applications (Hadoop YARN, Apache Mesos, Kubernetes, or Standalone Scheduler).
Worker Node: runs application code in the cluster.
Executor: a process launched for an application on a worker node; runs tasks, keeps data in memory or disk across them, and reads/writes external sources.
Task: a unit of work sent to one executor.

---
section: p2
style: green
---
::: cover
kicker: Part 2
logo: below
image: assets/logo-spark.png

# Spark SQL & DataFrames

Querying distributed data with Python and SQL {.lead}
:::

Notes:
[Draft] Part 2: the APIs you will use in PySpark — Spark SQL, DataFrames, reading data, aggregations and joins.

---
---
## Spark SQL

::: cards 2 big mt-l
- kicker: Three main APIs
  ### How you write queries
  - **SQL literal syntax** (`spark.sql(...)`)
  - **DataFrames** (Python, Scala, Java, R)
  - **Datasets** (Java and Scala only)
- kicker: Two back-end components
  ### Why it is fast
  - **Catalyst:** query optimiser
  - **Tungsten:** off-heap serialiser
:::

Notes:
[Draft] Whether you write SQL or DataFrame methods, Catalyst compiles both down to the same optimised execution plan.

---
---
## Spark DataFrame

::: row middle
::: col 3
- Spark SQL's **core abstraction**
- Conceptually equivalent to a **table** in a relational database
- Records (`Rows`) with a **known schema** and restricted data types (`StringType`, `IntegerType`, `DateType`, `BooleanType`, …)
- **Distributed** over the cluster and **untyped**
- Transformations on DataFrames are **lazy**!
:::
::: col 2 card flat
Example DataFrame {.kicker}

```text
+---+-------+---+---------+
| id|   name|age|     city|
+---+-------+---+---------+
|  1|tristan| 34| enschede|
|  2|   ruud| 35| enschede|
|  3|    jan| 65|  hengelo|
|  4|gerralt| 27|nijverdal|
|  5|    leo| 60|oldenzaal|
|  6|   theo| 62|    vasse|
|  7| willem| 59| enschede|
|  8|anthony| 51|   gronau|
|  9|  evert| 32| enschede|
+---+-------+---+---------+
```
:::
:::

Notes:
[Draft] "Lazy" means Spark builds a plan as you chain transformations and only runs it when you trigger an action like `show()` or `collect()`.

---
---
## Data sources

Spark reads from **CSV, JSON, Parquet, plain text, JDBC, Kafka, Cassandra, MongoDB, S3 / RustFS, …** {.lead}

When reading, you specify: **format**, **schema**, **read mode**, and **options**.

```python
df = (spark.read.format("csv")
    .option("header", "true")
    .schema(myManualSchema)
    .load("pathname"))
```

Notes:
[Draft] Specifying a schema avoids an extra pass over the data to infer types and prevents silent parsing surprises.

---
---
## DataFrame API: transformations vs actions

::: cards 2 big mt-l
- kicker: Transformations (lazy)
  ### Build the plan
  - `select`
  - `where` / `filter`
  - `limit`
  - `groupBy`
  - `orderBy`
  - `join`
- kicker: Actions (execute)
  ### Trigger the cluster
  - `show()`
  - `printSchema()`
  - `collect()`
  - `first()`
  - `count()`
  - `take(N)`
:::

Notes:
[Draft] Rule of thumb: transformations return a new DataFrame; actions print, count or bring results back to the driver.

---
---
## Spark WebUI

::: box card flat
<img src="assets/spark-webui.png" alt="Spark Master WebUI" style="max-height:530px;max-width:100%;width:auto;display:block;margin:0 auto;border-radius:10px">
:::

`http://localhost:8088` (see sample Docker project) {.caption .mt-s}

Notes:
[Draft] Use the Spark Master WebUI to inspect alive workers, CPU cores, memory and running applications (here Spark Connect on Spark 4.1.1).

---
---
## Initializing a SparkSession

:::row
```python
from pyspark.sql import SparkSession, Row
from pyspark.sql.types import StructType, StructField, StringType, IntegerType
from pyspark.sql.functions import col

spark = (SparkSession.builder
    .remote("sc://localhost:15002")
    .appName("SimpleApp")
    .getOrCreate())

spark.conf.getAll()
```
:::

:::row mt-s 
```text
{'spark.sql.warehouse.dir': 'file:/opt/spark/work-dir/spark-warehouse',
 'spark.driver.port': '45353',
 'spark.app.name': 'SimpleApp',
 'spark.hadoop.fs.s3a.vectored.read.max.merged.size': '2M',
 'spark.submit.pyFiles': '',
 'spark.app.submitTime': '1798472576252',
 'spark.sql.artifact.isolation.alwaysApplyClassloader': 'true',
 'spark.driver.extraJavaOptions': '-Djava.net.preferIPv6Addresses=false -XX:+IgnoreUnrecognizedVMOptions --add-modules=jdk.incubator.vector --add-opens=java.base/java.lang=ALL-UNNAMED --add-opens=java.base/java.lang.invoke=ALL-UNNAMED --add-opens=java.base/java.lang.reflect=ALL-UNNAMED --add-opens=java.base/java.io=ALL-UNNAMED --add-opens=java.base/java.net=ALL-UNNAMED --add-opens=java.base/java.nio=ALL-UNNAMED --add-opens=java.base/java.util=ALL-UNNAMED --add-opens=java.base/java.util.concurrent=ALL-UNNAMED --add-opens=java.base/java.util.concurrent.atomic=ALL-UNNAMED --add-opens=java.base/jdk.internal.ref=ALL-UNNAMED --add-opens=java.base/sun.nio.ch=ALL-UNNAMED --add-opens=java.base/sun.nio.cs=ALL-UNNAMED --add-opens=java.base/sun.security.action=ALL-UNNAMED --add-opens=java.base/sun.util.calendar=ALL-UNNAMED --add-opens=java.security.jgss/sun.security.krb5=ALL-UNNAMED -Djdk.reflect.useDirectMethodHandle=false -Dio.netty.tryReflectionSetAccessible=true -Dio.netty.allocator.type=pooled -Dio.netty.handler.ssl.defaultEndpointVerificationAlgorithm=NONE --enable-native-access=ALL-UNNAMED',
 'spark.submit.deployMode': 'client',
 'spark.master': 'spark://spark-master:7077',
 'spark.app.id': 'app-20261228154257-0000',
 'spark.executor.extraJavaOptions': '-Djava.net.preferIPv6Addresses=false -XX:+IgnoreUnrecognizedVMOptions --add-modules=jdk.incubator.vector --add-opens=java.base/java.lang=ALL-UNNAMED --add-opens=java.base/java.lang.invoke=ALL-UNNAMED --add-opens=java.base/java.lang.reflect=ALL-UNNAMED --add-opens=java.base/java.io=ALL-UNNAMED --add-opens=java.base/java.net=ALL-UNNAMED --add-opens=java.base/java.nio=ALL-UNNAMED --add-opens=java.base/java.util=ALL-UNNAMED --add-opens=java.base/java.util.concurrent=ALL-UNNAMED --add-opens=java.base/java.util.concurrent.atomic=ALL-UNNAMED --add-opens=java.base/jdk.internal.ref=ALL-UNNAMED --add-opens=java.base/sun.nio.ch=ALL-UNNAMED --add-opens=java.base/sun.nio.cs=ALL-UNNAMED --add-opens=java.base/sun.security.action=ALL-UNNAMED --add-opens=java.base/sun.util.calendar=ALL-UNNAMED --add-opens=java.security.jgss/sun.security.krb5=ALL-UNNAMED -Djdk.reflect.useDirectMethodHandle=false -Dio.netty.tryReflectionSetAccessible=true -Dio.netty.allocator.type=pooled -Dio.netty.handler.ssl.defaultEndpointVerificationAlgorithm=NONE --enable-native-access=ALL-UNNAMED',
 'spark.driver.host': '6e7adbf3ae04',
 'spark.hadoop.fs.s3a.vectored.read.min.seek.size': '128K',
 'spark.jars': '',
 'spark.sql.artifact.isolation.enabled': 'true',
 'spark.app.startTime': '1798472577010',
 'spark.executor.id': 'driver'}

```
:::


Notes:
[Draft] `remote("sc://localhost:15002")` connects via Spark Connect to the cluster in Docker. You can inspect active settings with `spark.conf.getAll`.

---
---
## Creating a Spark DataFrame
::: cards 2 tight mt-s
- kicker: 1 · Without schema
::: row mt-s
  ```python
  people = [(1, 'tristan', 34, 'enschede'),
            (2, 'ruud', 35, 'enschede'),
            (3, 'jan', 65, 'hengelo')]
  df = spark.createDataFrame(people)

  df.show()
  ```
:::
::: row frag mt-s 

```text
+---+-------+---+--------+
| _1|     _2| _3|      _4|
+---+-------+---+--------+
|  1|tristan| 34|enschede|
|  2|   ruud| 35|enschede|
|  3|    jan| 65| hengelo|
+---+-------+---+--------+
```
:::

- kicker: inferred schema:

::: row mt-s
  ```python
df.printSchema()
  ```
:::
::: row  frag mt-s
```text
root
 |-- _1: long (nullable = true)
 |-- _2: string (nullable = true)
 |-- _3: long (nullable = true)
 |-- _4: string (nullable = true)
```
:::

:::

---
---
## Creating a Spark DataFrame
::: cards 2 tight mt-s
- kicker: 2  With Row names
::: row mt-s
  ```python
df = spark.createDataFrame(
  [Row(id=1, name='tristan', age=34, city='enschede'), 
Row(id=2, name='ruud', age=35, city='enschede'), 
Row(id=3, name='jan', age=65, city='hengelo')])

df.show()
  ```
:::
::: row frag mt-s
```text
+---+-------+---+--------+
| id|   name|age|    city|
+---+-------+---+--------+
|  1|tristan| 34|enschede|
|  2|   ruud| 35|enschede|
|  3|    jan| 65| hengelo|
+---+-------+---+--------+
```
:::

- kicker: inferred schema:
::: row mt-s
  ```python
df.printSchema()
  ```
:::
::: row frag mt-s
```text
root
 |-- id: long (nullable = true)
 |-- name: string (nullable = true)
 |-- age: long (nullable = true)
 |-- city: string (nullable = true)
```
:::

:::

---
---

## Creating a Spark DataFrame
::: cards 2 tight mt-s
- kicker: 3  With explicit schema
::: row mt-s

  ```python
people = [(1, 'tristan',34,'enschede'), (2,'ruud',35, 'enschede'), 
   (3, 'jan', 65, 'hengelo')]
people_schema = StructType([
    StructField('id', IntegerType(), False), 
    StructField('name',StringType(),False),
    StructField('age',IntegerType(),True),
    StructField('city',StringType(),True)])
df = spark.createDataFrame(people, people_schema)
df.show()
  ```
:::
::: row frag mt-s
```text
+---+-------+---+--------+
| id|   name|age|    city|
+---+-------+---+--------+
|  1|tristan| 34|enschede|
|  2|   ruud| 35|enschede|
|  3|    jan| 65| hengelo|
+---+-------+---+--------+
```
:::

- kicker: schema:
::: row mt-s
  ```python
df.printSchema()
  ```
:::
::: row frag mt-s
```text
root
 |-- id: integer (nullable = false)
 |-- name: string (nullable = false)
 |-- age: integer (nullable = true)
 |-- city: string (nullable = true)
```
:::

:::

Notes:
In production pipelines, prefer explicit schemas (`StructType`) so type mismatches fail loudly.

---
---

## Querying: DataFrame API vs Spark SQL

::: cards 3 tight mt-s
- kicker: DataFrame
::: box small
```text
+---+-------+---+---------+
| id|   name|age|     city|
+---+-------+---+---------+
|  1|tristan| 34| enschede|
|  2|   ruud| 35| enschede|
|  3|    jan| 65|  hengelo|
|  4|gerralt| 27|nijverdal|
|  5|    leo| 60|oldenzaal|
|  6|   theo| 62|    vasse|
|  7| willem| 59| enschede|
|  8|anthony| 51|   gronau|
|  9|  evert| 32| enschede|
+---+-------+---+---------+
```
:::

- kicker: Spark Dataframe API 
::: row
```python
detailDf = df.select(
  ['name','city'])
detailDf.show()
```
:::
::: row frag mt-s
```text
+-------+---------+
|   name|     city|
+-------+---------+
|tristan| enschede|
|   ruud| enschede|
|    jan|  hengelo|
|gerralt|nijverdal|
|    leo|oldenzaal|
|   theo|    vasse|
| willem| enschede|
|anthony|   gronau|
|  evert| enschede|
+-------+---------+
```
:::

- kicker: Spark SQL 
frag: yes
::: row
```python
df.createOrReplaceTempView('lecturers')
detailDf = spark.sql("""SELECT name, age
    FROM lecturers""")
detailDf.show()
```
:::
::: row mt-s
```text
+-------+---+
|   name|age|
+-------+---+
|tristan| 34|
|   ruud| 35|
|    jan| 65|
|gerralt| 27|
|    leo| 60|
|   theo| 62|
| willem| 59|
|anthony| 51|
|  evert| 32|
+-------+---+
```
:::
:::

---
---

## Querying: DataFrame API vs Spark SQL

::: cards 3 tight mt-s
- kicker: DataFrame
::: box small
```text
+---+-------+---+---------+
| id|   name|age|     city|
+---+-------+---+---------+
|  1|tristan| 34| enschede|
|  2|   ruud| 35| enschede|
|  3|    jan| 65|  hengelo|
|  4|gerralt| 27|nijverdal|
|  5|    leo| 60|oldenzaal|
|  6|   theo| 62|    vasse|
|  7| willem| 59| enschede|
|  8|anthony| 51|   gronau|
|  9|  evert| 32| enschede|
+---+-------+---+---------+
```
:::

- kicker: Filter

```python
from pyspark.sql.functions 
    import col
(df.filter(
  col('city') == 'enschede')
 ).show()
```

::: box frag mt-s
```text
+---+-------+---+--------+
| id|   name|age|    city|
+---+-------+---+--------+
|  1|tristan| 34|enschede|
|  2|   ruud| 35|enschede|
|  7| willem| 59|enschede|
|  9|  evert| 32|enschede|
+---+-------+---+--------+

```
:::
- kicker: Spark SQL
frag: yes
```python
df.createOrReplaceTempView('lecturers')
detailDf = spark.sql(
    """SELECT name, age
      FROM lecturers""")
detailDf.show()
```

::: box mt-s

```text
+-------+---+
|   name|age|
+-------+---+
|tristan| 34|
|   ruud| 35|
|    jan| 65|
|gerralt| 27|
|    leo| 60|
|   theo| 62|
| willem| 59|
|anthony| 51|
|  evert| 32|
+-------+---+
```
:::

:::

---
---
## Filtering & chaining operations
::: cards 3 tight mt-s
- kicker: DataFrame

::: box small
```text
+---+-------+---+---------+
| id|   name|age|     city|
+---+-------+---+---------+
|  1|tristan| 34| enschede|
|  2|   ruud| 35| enschede|
|  3|    jan| 65|  hengelo|
|  4|gerralt| 27|nijverdal|
|  5|    leo| 60|oldenzaal|
|  6|   theo| 62|    vasse|
|  7| willem| 59| enschede|
|  8|anthony| 51|   gronau|
|  9|  evert| 32| enschede|
+---+-------+---+---------+
```
:::

- kicker: Filter by city 
::: row
```python
from pyspark.sql.functions 
    import col

(df.filter(
  col('city') == 'enschede')
).show()
```
:::
::: box frag mt-s
```text
+---+-------+---+--------+
| id|   name|age|    city|
+---+-------+---+--------+
|  1|tristan| 34|enschede|
|  2|   ruud| 35|enschede|
|  7| willem| 59|enschede|
|  9|  evert| 32|enschede|
+---+-------+---+--------+
```
:::

- kicker: Chain transformations
frag: yes

```python
(df.select('name', 'age')
   .where(col('age') < 40)
   .orderBy('age')
).show()
```

::: box mt-s
```text
+-------+---+
|   name|age|
+-------+---+
|gerralt| 27|
|  evert| 32|
|tristan| 34|
|   ruud| 35|
+-------+---+
```
:::
:::

Notes:
[Draft] `where()` and `filter()` are aliases in PySpark.

---
---
## Aggregations

::: row middle
::: col 3
```python
from pyspark.sql.functions import avg

(df.groupby('city')
   .agg(avg('age'))
).show()
```

Other aggregation functions:
- `count`, `count_distinct`
- `first`, `last`
- `min`, `max`, `sum`
- variance and standard deviation
:::
::: col 2 card flat
Output {.kicker}

```text
+-------+---------+
|   name|     city|
+-------+---------+
|tristan| enschede|
|   ruud| enschede|
|    jan|  hengelo|
|gerralt|nijverdal|
|    leo|oldenzaal|
|   theo|    vasse|
| willem| enschede|
|anthony|   gronau|
|  evert| enschede|
+-------+---------+
```
:::
:::

Notes:
[Draft] Remind students that `groupby` triggers a shuffle across the cluster so rows with the same key land on the same executor.

---
---
## Joining DataFrames

```python
shopsDF = shopsDF.withColumnRenamed('city','sCity')
jdf = lecturersDF.join(shopsDF, lecturersDF.city == shopsDF.sCity).orderBy("name")
jdf.select(jdf.name, jdf.shopName, jdf.city).show()
```

::: row mt-m
::: col
`lecturersDF` (sample) {.kicker}


```text
+---+-------+---+---------+
| id|   name|age|     city|
+---+-------+---+---------+
|  4|gerralt| 27|nijverdal|
|  9|  evert| 32| enschede|
```
:::
::: col
`shopsDF` (sample) {.kicker}
```text
+---+--------+--------+
| id|   sCity|shopName|
+---+--------+--------+
|  1|enschede| Blokker|
|  3|enschede|    Hema|
|  6|enschede| Primark|
+---+--------+--------+
```
:::
::: col frag
Result (top 5) {.kicker}
```text
+-----+--------+--------+
| name|shopName|    city|
+-----+--------+--------+
|evert| Primark|enschede|
|evert|    Hema|enschede|
|evert| Blokker|enschede|
| ruud| Primark|enschede|
| ruud|    Hema|enschede|
+-----+--------+--------+
```
:::
:::

Notes:
[Draft] Notice that a join on `city` produces one row per matching pair — both `city` columns are kept unless you join by column name string (`on="city"`).

---
section: p3
style: green
---
::: cover
kicker: Part 3
logo: below

# Structured Streaming

Processing unbounded data continuously {.lead}
:::

Notes:
[Draft] Part 3: extending the exact same DataFrame API to live, never-ending streams.

---
---
## Problem: data is not static

::: cards 2 big mt-l
- kicker: Classic batch scenario
  ### Bounded data
  Size is **fixed or limited**. We run a batch job every day, week or month to collect and process it.

  *Example:* towns in the Netherlands
- kicker: Streaming scenario
  ### Unbounded data
  Size is **unlimited** and arrives continuously — we want to analyse it continuously too.

  *Examples:* Instagram posts, fraud detection, trading, server logs
:::

Notes:
(Original notes) Most data is unbounded data. The main reason we mostly use static data is legacy reasons.

---
---
## Spark Streaming ecosystem

![[diagrams/streaming-ecosystem.svg|mt-m]]

Notes:
(Original notes) Fast recovery from failures and stragglers. Better load balancing and resource usage. Combines streaming data with static datasets and interactive queries. Native integration with advanced processing libraries (SQL, machine learning, graph processing).

---
---
## Data stream as an unbounded table

![[diagrams/unbounded-table.svg|mt-m]]

Notes:
[Draft] This is the central idea of Structured Streaming: treat incoming events as rows constantly appended to an input table that never ends.

---
---
## Structured Streaming processing model

![[diagrams/streaming-model.svg|mt-m]]

Notes:
(Original notes) https://spark.apache.org/docs/latest/structured-streaming-programming-guide.html
[Draft] You write a batch-like query once; Spark's SQL planner turns it into incremental execution on every trigger.

---
---
## Output modes

Structured Streaming supports three output modes: {.lead}

::: cards 3 mt-l
- kicker: Append
  ### New rows only
  Only rows appended to the result table since the last trigger. Valid when existing rows **cannot change** (e.g. `map()`).
- kicker: Complete
  ### Entire result table
  The **whole updated result table** is written to storage on every trigger.
- kicker: Update
  ### Changed rows only
  Only rows **updated** since the last trigger are written. Needs a sink that supports in-place updates (e.g. MySQL).
:::

Notes:
[Draft] Choosing the right output mode depends on whether your query updates past rows and whether your sink can handle updates.

---
---
## Example: counting phone events

How many actions of each type happened per hour? {.lead}

```python
# schema: [phoneId: string, time: timestamp, action: string]
inputDF = spark.readStream.json("s3://logs")

(inputDF
    .groupBy("action", window("time", "1 hour"))
    .count()
    .writeStream.format("jdbc")
    .start("jdbc:mysql://..."))
```

Notes:
[Draft] Another example from the deck: running average signal strength per phone — `avgSignalDF = eventsDF.groupBy("deviceID").avg("signal")`. Notice how identical this looks to batch PySpark!

---
---
## Data does not always arrive in order

![[diagrams/late-data.svg|mt-m]]

Notes:
[Draft] A record generated at 12:04 arrives at 12:11 — after the 12:10 trigger already ran. Spark updates the older 12:00–12:10 window with the late event.

---
---
## Non-overlapping: tumbling windows

```python
eventsDF.groupBy(window("eventTime", "5 minutes")).count()
```

![[diagrams/tumbling-window.svg|mt-s]]

Notes:
[Draft] Each event maps to **exactly one** 5-minute window based on its *event time* (not when it arrived).

---
---
## Overlapping: sliding windows

```python
eventsDF.groupBy(window("eventTime", "10 minutes", "5 minutes")).count()
```

![[diagrams/sliding-window.svg|mt-s]]

Notes:
[Draft] Window length is 10 minutes, sliding interval is 5 minutes — each event can contribute to two overlapping windows.

---
---
## Watermarking

Late data can update older windows — **we can't keep every window in memory forever!** {.lead}

Solution: define a maximum *lateness* using a **watermark**.

```python
windowedCountsDF = (eventsDF
    .withWatermark("eventTime", "10 minutes")
    .groupBy(
        "deviceId",
        window("eventTime", "10 minutes", "5 minutes"))
    .count())
```

Notes:
[Draft] Once event time advances more than 10 minutes past a window's end, Spark may drop that window's state from memory.

---
---
## Stream-stream joins

Example: join ad **impressions** and ad **clicks** on `adId`. {.lead}

![[diagrams/stream-join.svg|mt-s]]

```python
impressions = spark.readStream(...).load()   # [adId, impressionTime, ...]
clicks      = spark.readStream(...).load()   # [adId, clickTime, ...]
joined      = impressions.join(clicks, "adId")
```

Notes:
(Original notes) Need to take into account late data as well: buffers for both streams and watermarking.
[Draft] Spark buffers both streams in state so a click arriving minutes after its impression can still match.

---
style: tint
---
Quick check {.kicker}

## Test yourself

::: cards 3 quiz
- num: 1
  answer: → Lazy evaluation
  You chain `.select()`, `.filter()` and `.orderBy()` in PySpark, and **nothing runs** yet. Why?
- num: 2
  answer: → Update (or Complete)
  You aggregate counts over time windows in a stream. Why can't you use **Append** mode without a watermark?
- num: 3
  answer: → Bounds state in memory
  What problem does `.withWatermark("eventTime", "10 minutes")` solve?
:::

Notes:
[Draft] One minute in pairs, then reveal one answer per click.
1: Transformations are lazy; Spark only executes them when an action like `show()`, `count()` or `collect()` is called.
2: Existing rows can still change when late data arrives — Append only emits final, unchanging rows.
3: It sets maximum lateness so Spark can evict old windows instead of keeping state in memory forever.

---
---
## Key takeaways

::: steps 2
**Batch** processes stored datasets at once; **streaming** processes events continuously
**HDFS** splits files into replicated blocks; **Spark** adds fast **in-memory** execution
Spark runs a **Driver** (`SparkContext`) talking via a **Cluster Manager** to **Executors**
**Spark SQL** & **DataFrames** use **Catalyst** + **Tungsten** and evaluate **lazily**
**Structured Streaming** treats a stream as an **unbounded table** with incremental triggers
Use **windows**, **output modes** and **watermarks** to handle time and late data
:::

Notes:
[Draft] Go back to the learning goals on slide 2 and check if everyone feels confident with them.

---
---
## Further reading

::: cards 2 mt-l
- kicker: Docs
  ### [Structured Streaming Programming Guide](https://spark.apache.org/docs/latest/structured-streaming-programming-guide.html)
  Unbounded tables, output modes, windows and watermarking {.small}
- kicker: Docs
  ### [Spark Streaming documentation](https://spark.apache.org/docs/latest/streaming/index.html)
  Official Apache Spark streaming overview {.small}
:::

Notes:
[Draft] Both links come from the original Week 4 speaker notes and final slide.

---
section: as
---
## Today's assignment

::: cards 1 big mt-l
- kicker: Homework · Spark
  logo: assets/logo-spark.png
  class: outline
  ### Apache Spark
  Distributed data processing with PySpark
:::

Full instructions on **Brightspace**. {.lead .mt-l}

Notes:
[Draft] Add deadline and sign-off details here once known.

---
style: green
---
::: cover
logo: top-right

# Questions? {.huge}

::: box next-week
Next week {.kicker}

MLflow: experiment tracking & model registry
:::
:::

Notes:
[Draft] Questions. Next week: tracking experiments and registering models with MLflow.

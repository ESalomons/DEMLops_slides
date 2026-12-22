---
deck: DEM · Week 2 — Data ingestion with Kafka
agenda: org=Organization | p1=Part 1 · Event streaming | p2=Part 2 · Inside Kafka | as=Assignment
---

<!-- =====================================================================
  Week 2 slides. Build: python deck/build.py week2 --watch
  Format cheat sheet: deck/README.md
  ===================================================================== -->

---
style: green
---
::: cover
bg: pipes
kicker: Week 2
logo: bottom-left
image: assets/logo-kafka.png

# Data Engineering<br>& MLOps

Data ingestion with Apache Kafka {.lead}
:::

Notes:
[Draft] Welcome back. Last week: the big picture and Airflow. Today: the first step of the pipeline, getting data in, with Kafka.

---
section: org
---
## Today

::: row
::: col 3
After this lesson you can… {.kicker}

::: steps
explain what an **event streaming platform** does
explain a **log** and the **publish / subscribe** model
name Kafka's parts: **broker, topic, partition, record**
explain how **keys, consumer groups and replicas** work
:::
:::
::: col 2 card flat
Agenda {.kicker}

::: agenda
:::
:::
:::

Notes:
[Draft] Read the goals out loud; we come back to them on the takeaways slide at the end.

---
---
## Machine learning pipeline

![[diagrams/ml-pipeline.svg]]

Notes:
(Original notes)
Ingestion: data is processed into a format that the following components can digest.
Validation focuses on checking that the statistics of the new data are as expected (e.g., the range, number of categories, and distribution of categories). If not, it should alert the data scientist in case of anomalies.
Preprocessing: conversion of inputs.

[Draft] Today we zoom in on the first box: ingestion.

---
section: p1
style: green
---
::: cover
kicker: Part 1
logo: below

# Event streaming

Logs, publish / subscribe and Kafka {.lead}
:::

Notes:
[Draft] Part 1: the ideas behind Kafka, before we look inside.

---
---
## What is Kafka?

Kafka is an **event streaming platform**, combining three key capabilities: {.lead}

::: cards 3 mt-l
- kicker: 1 · Publish & subscribe
  ### Write and read
  To publish (write) and subscribe to (read) **streams of events**
- kicker: 2 · Store
  ### Keep
  To store streams of events **durably and reliably**, for as long as you want
- kicker: 3 · Process
  ### React
  To process streams of events **as they occur**, or retrospectively
:::

Notes:
[Draft] An event is something that happened: a click, a payment, a sensor reading. Ask students for examples of event streams in apps they use.

---
---
## Log-based messaging systems

- A **log** consists of messages with timestamps (*events*)
- **Append-only**: messages are added to the log and never updated

![[diagrams/log.svg|mt-l]]

Notes:
[Draft] Compare with a server log file: new lines are always written at the bottom, old lines are never changed. Click: a new event is appended at the end.

---
---
## Publish / subscribe model

- **Producers** add messages to the log (*publish*)
- **Consumers** connect to the log and pull messages from it (*subscribe*)

![[diagrams/pubsub.svg|mt-l]]

Notes:
[Draft] Producers and consumers don't know each other: they only know the log. Each consumer reads at its own pace and keeps its own position.

---
---
## Kafka

::: row middle
::: col 2
- A distributed **messaging system**
- **Publish and subscribe** to streams of events
- **Store** streams of events in a cluster, in a fault-tolerant, durable way
- Optimised for processing streams in *(sort of) real time*
:::
::: col 3
![[diagrams/kafka-hub.svg]]
:::
:::

Notes:
(Original notes) Developed at LinkedIn.

[Draft] The picture: many systems write to Kafka and many read from it. Kafka sits in the middle, so the systems don't need direct connections to each other.

---
section: p2
style: green
---
::: cover
kicker: Part 2
logo: below
image: assets/logo-kafka.png

# Inside Kafka

Brokers, topics, partitions and consumers {.lead}
:::

Notes:
[Draft] Part 2: how Kafka is built, and why that makes it fast and safe.

---
---
## Kafka terminology

::: row middle
::: col 3
![[diagrams/cluster.svg]]
:::
::: col 2
- Kafka runs as a **cluster** of one or more servers (**brokers**)
- The cluster stores streams of events (**records**) in categories (**topics**)
- A record consists of a **key**, a **value** and a **timestamp**

::: box card flat mt-m
A record {.kicker}

| | |
|---|---|
| key | `user-42` |
| value | `{"page": "/cart"}` |
| timestamp | `2026-02-09 09:00:12` |
:::
:::
:::

Notes:
(Original notes)
A Kafka cluster consists of one or more servers (Kafka brokers) running Kafka. Producers are processes that push records into Kafka topics within the broker. A consumer pulls records off a Kafka topic.
Running a single Kafka broker is possible but it doesn't give all the benefits that Kafka in a cluster can give, for example, data replication.

---
---
## Topics and partitions

![[diagrams/topics.svg]]

Notes:
[Draft] One broker with three topics; each topic is split into two partitions. Click 1: a producer sends a record to a topic and partition. Click 2: consumers, alone or in a group, read from a topic and partition.

---
---
## Records are numbered in order

Every record in a partition gets the next number: its **offset**. {.lead}

![[diagrams/offsets.svg|mt-l]]

Notes:
(Original notes) Records are numbered in order.

[Draft] Click: every consumer remembers its own offset, so two consumers can read the same partition at a different pace. Order is only guaranteed within one partition, not across a whole topic.

---
---
## Same key, same partition

The producer picks the partition from the **key**: all events of one user end up in one partition, in order. {.lead}

![[diagrams/keys.svg|mt-l]]

Notes:
(Original notes) Same user produces to same partition.

[Draft] A, B and C are user IDs used as keys. hash(key) always gives the same partition for the same key.

---
style: tint
---
## Topics & partitions: the rules

- Each topic has a **retention period**: how long records are kept. It could be infinitely long.
- Topics are divided into **partitions**
- Partitions are **distributed** over multiple servers and **replicated** across a configurable number of servers
- Producers choose the **topic** and **partition** they want to publish to

Notes:
(Original notes)
Same key → same partition.
Distribution of partitions: parallelism.
https://www.cloudkarafka.com/blog/part1-kafka-for-beginners-what-is-apache-kafka.html

---
---
## Partitions are spread over brokers

Each broker does part of the work: producers and consumers use them **in parallel**. {.lead}

![[diagrams/brokers.svg|mt-m]]

Notes:
(Original notes) Each partition contains data from another user; based on key...

[Draft] Topic clicks has three partitions, one on each broker. Topic uploads has two. More partitions → more parallel work.

---
---
## Consumers

::: row middle
::: col
- Consumers can form **consumer groups**
- Each record published to a topic is delivered to **only one consumer** within each subscribing group
- Effectively a way to **balance the load** among a group of consumers
:::
::: col
![[diagrams/consumer-groups.svg]]
:::
:::

Notes:
(Original notes) In this example different consumers are responsible for different partitions, so they can be read in parallel.

[Draft] Click: a second group reads the same topic independently. With only two consumers, each one handles two partitions.

---
---
## Replicas of a partition

::: row middle
::: col 2
- Replicas: *backups* of a partition
- They exist solely to **prevent data loss**
- Producers and consumers never read from or write to a replica
- They do **not** help to increase producer or consumer parallelism!
- Kafka tolerates **numReplicas − 1** dead brokers before losing data
- LinkedIn: numReplicas = 2 → **1 broker can die**
:::
::: col 3
![[diagrams/replicas.svg]]
:::
:::

Notes:
[Draft] numReplicas counts the leader too (the "replication factor"). Click: broker 1 dies; the replica of partition 0 on broker 2 becomes the new leader, so nothing is lost.
[Draft] Fine print for curious students: since Kafka 2.4 consumers can be configured to read from a nearby replica. By default they read from the leader.

---
style: tint
---
Quick check {.kicker}

## Test yourself

::: cards 3 quiz
- num: 1
  answer: → 4 (2 sit idle)
  A topic has **4 partitions**. A consumer group has **6 consumers**. How many of them receive records?
- num: 2
  answer: → user ID as key
  All events of one user must be processed **in order**. How do you make sure?
- num: 3
  answer: → 2
  A topic has **3 replicas** per partition. How many brokers can fail without losing data?
:::

Notes:
[Draft] One minute in pairs, then reveal one answer per click.
1: 4. Each partition goes to one consumer in the group, so 2 consumers sit idle.
2: use the user ID as the key: same key, same partition, so the order is kept.
3: 2 (numReplicas − 1).

---
---
## Key takeaways

::: steps 2
Kafka is an **event streaming platform**: publish, store and process streams of events
A **log** is append-only: new events at the end, never updated
**Producers** publish, **consumers** subscribe; they only know the topic
A **topic** is split into **partitions**, spread over the **brokers** of a cluster
Same **key** → same partition → events stay in order
**Consumer groups** share the load; **replicas** prevent data loss
:::

Notes:
[Draft] Go back to the learning goals: can everyone do these now?

---
---
## Further reading

::: cards 2 mt-l
- kicker: Slides
  ### [Kafka fundamentals presentation](https://inoio.github.io/slides-kafka-fundamentals/)
  A longer walk through the same ideas {.small}
- kicker: Blog
  ### [Kafka for beginners](https://www.cloudkarafka.com/blog/part1-kafka-for-beginners-what-is-apache-kafka.html)
  Topics, partitions and consumers explained {.small}
:::

Notes:
[Draft] The second link comes from the original speaker notes of the Topics & partitions slide.

---
section: as
---
## Today's assignment

::: cards 1 big mt-l
- kicker: Homework · sign-off
  class: outline
  ### Kafka (Redpanda)
:::

Full instructions on **Brightspace**. {.lead .mt-l}

Notes:
[Draft] Redpanda is a Kafka-compatible streaming platform: the same producer and consumer code works. Add deadline and sign-off details here once known.

---
style: green
---
::: cover
logo: top-right

# Questions? {.huge}

::: box next-week
Next week {.kicker}

RustFS & DVC: storing and versioning data
:::
:::

Notes:
[Draft] Questions. Next week: storage with RustFS and versioning with DVC.

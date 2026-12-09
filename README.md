<h1 align="center">Compiling Operational Knowledge for Dynamic Assortment: LLM-Guided Policy Learning under Resource Constraints</h1>
<p align="center">
  <a href="#overview">Overview</a> ·
  <a href="#data">Data</a> ·
  <a href="results/README.md">Tables</a> ·
  <a href="reproduce_results.ipynb">Reproduce results</a> ·
  <a href="experiment/README.md">Experiment code</a>
</p>

## Overview

Dynamic assortment policies spend scarce resources across successive customer requests. Expedia hotel inventory is consumed on booking. KuaiSearch exposure capacity is consumed on display. In both settings, a decision changes the resources available to serve later requests.

The framework uses an LLM during offline development to propose executable programs. The **Global State Builder (S)** enriches the policy input with relationships among demand, remaining resources, and available candidates. The **Local Reward Reshaper (R)** provides auxiliary feedback during training. At inference, the trained policy uses S and a feasibility mask to select the assortment.

## Data

The experiments cover nine settings built from Expedia and KuaiSearch-Lite. The data guide lists the dataset sources, train, validation and test counts, market and query tiers, and the revenue metrics. [Read the data guide](data/README.md)

| Directory | Contents |
| --- | --- |
| [`results/`](results/) | CSVs indexed by manuscript table |
| [`data/`](data/) | Data sources and evaluation splits |
| [`scripts/`](scripts/) | Table rendering |
| [`experiment/`](experiment/) | Selected implementation modules and a CPU example |

The [results index](results/README.md) lists Tables 1–8 from the main text of the manuscript. The [reproduction notebook](reproduce_results.ipynb) reads the CSVs and displays the tables. The implementation covers feasible assortment selection, A2C updates, customer-response evaluation, and resource accounting.

The [MIT License](LICENSE) applies to the released software and its documentation. The result summaries accompany this research artifact. Access to the underlying platform interaction datasets follows their respective provider terms.

<p align="center">
  <img src="assets/banner.svg" alt="Mapping the Crisis Data Funding Ecosystem" width="100%">
</p>

# CRAF'd Crisis Data Funding Ecosystem Analysis

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](https://numpy.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)](https://matplotlib.org/)
[![seaborn](https://img.shields.io/badge/seaborn-4C72B0)](https://seaborn.pydata.org/)
[![Plotly](https://img.shields.io/badge/Plotly-3F4F75?logo=plotly&logoColor=white)](https://plotly.com/python/)
[![NetworkX](https://img.shields.io/badge/NetworkX-2C5BB4)](https://networkx.org/)

A strategic data analysis of the global crisis data and analytics funding ecosystem, prepared for the
**Complex Risk Analytics Fund (CRAF'd)**, the United Nations multi-partner trust fund that invests in
crisis data and analytics. Using the relational export of CRAF'd's [Crisis Data Funding Compass](https://compass.crafd.io/)
(92 organizations, 226 projects, 242 funding agencies, 82 donors), it maps who funds whom, measures
collaboration and concentration risk, and turns the findings into three actionable recommendations for
CRAF'd Secretariat leadership, delivered as a Jupyter notebook, a metrics script and a slide deck.

## Features

- **Ecosystem snapshot**: scale of organizations, projects, agencies, donors and themes, plus counts of every relationship type.
- **Interactive network graph** (NetworkX + Plotly): 560 nodes and 1,214 edges linking funders, organizations and projects.
- **Synergy analysis**: shows that **~90% of projects involve a single organization** while many actors cover the same themes.
- **Resilience analysis**: geographic and actor-type concentration, Pareto curve and HHI. **The top 5 countries hold ~75% of organizations**, and UN, NGO and academic actors make up ~72%.
- **Data-gap assessment**: ~33% of organizations lack budget data, with no capability metadata and no temporal tracking.
- **Three recommendations**:
  1. *Build a collaboration platform* that matches partners by theme, geography, capability and timeframe, with funding premiums for joint proposals.
  2. *Diversify* across underrepresented geographies, private-sector and research partners, and emerging themes.
  3. *Data governance and standards*: reporting routines, a capability taxonomy, and annual snapshots for forecasting.
- **CLI metrics script** (`craf_metrics.py`) to reproduce the headline numbers quickly.

## Visualization

### Analysis flow

```mermaid
flowchart LR
    A[Crisis Data Funding Compass<br/>12 relational CSV tables] --> B[Load & join<br/>pandas]
    B --> C[Ecosystem snapshot<br/>& data quality]
    B --> D[Network graph<br/>NetworkX + Plotly]
    B --> E[Synergy analysis<br/>collaboration patterns]
    B --> F[Resilience analysis<br/>HHI · Pareto · concentration]
    B --> G[Data-gap assessment]
    C & D & E & F & G --> H[3 strategic recommendations]
    H --> I[Notebook report]
    H --> J[Slide deck for CRAF'd]
```

### Data model

```mermaid
erDiagram
    COUNTRIES ||--o{ DONORS : based_in
    DONORS ||--o{ AGENCIES : operates
    AGENCIES }o--o{ ORGANIZATIONS : funds
    AGENCIES }o--o{ PROJECTS : funds
    ORGANIZATIONS }o--o{ PROJECTS : implements
    ORGANIZATION_TYPES ||--o{ ORGANIZATIONS : classifies
    PROJECTS }o--o{ THEMES : tagged_with
    TYPES ||--o{ THEMES : groups
```

### Screenshots

| Slide deck: title | Slide deck: fragmented ecosystem |
|---|---|
| ![Title slide](assets/screenshots/slide-title.png) | ![Fragmented ecosystem slide](assets/screenshots/slide-fragmented-ecosystem.png) |

**Ecosystem snapshot** (notebook output)

![Ecosystem snapshot](assets/screenshots/ecosystem-snapshot.png)

**Concentration and systemic risk** (notebook output)

![Concentration risk](assets/screenshots/concentration-risk.png)

## Project Structure

```
.
├── assets/
│   ├── banner.svg                        # README banner
│   └── screenshots/                      # Slide and notebook chart images used in this README
├── src/
│   ├── CRAFD_Ecosystem_Analysis.ipynb    # Main analysis: snapshot, network, synergy, resilience, data gaps, recommendations
│   └── craf_metrics.py                   # CLI script that reproduces the key metrics
├── DATA.md                               # Dataset overview and data dictionary
└── LICENSE                               # Proprietary license
```

## Data

The dataset is a snapshot of the [Crisis Data Funding Compass](https://compass.crafd.io/), maintained by the
[Complex Risk Analytics Fund (CRAF'd)](https://crafd.io). Funding relationships are binary (there are no amounts at project level),
and budget fields are partial and indicative. See [DATA.md](DATA.md) for the full data dictionary and limitations.

## License

Copyright (c) 2026. All rights reserved. See [LICENSE](LICENSE).
The CRAF'd dataset, name and branding belong to their respective owners.

## Sources

- United Nations emblem (banner): [Wikimedia Commons – UN emblem blue.svg](https://commons.wikimedia.org/wiki/File:UN_emblem_blue.svg). The emblem is the property of the United Nations and its use is restricted; it is shown here only to identify the client context and does not imply endorsement by the United Nations.
- Dataset: [Crisis Data Funding Compass](https://compass.crafd.io/) by the [Complex Risk Analytics Fund (CRAF'd)](https://crafd.io).

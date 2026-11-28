# Crisis Data Funding Compass – Assessment Dataset

**Export Date:** April 2026
**Source:** Complex Risk Analytics Fund (CRAF’d)

## Overview

This export contains data from the [**Crisis Data Funding Compass**](https://compass.crafd.io/), an overview of the crisis data funding ecosystem.

This dataset provides a structured view of the global **crisis data and analytics funding ecosystem**. It captures relationships between donors, agencies, organizations, projects, and thematic areas.

The data is relational and reflects how different actors are connected through funding and collaboration. It is intended to support exploratory analysis and strategic insights into the structure of the ecosystem.

## Dataset Structure

The dataset is organized across multiple CSV files. Key entities and relationships include:

### Core Entities

- **countries** – Reference list of countries and entities
- **donors** – Funding entities, linked to countries
- **agencies** – Implementing or intermediary agencies linked to donors
- **organizations** – Data and analytics providers (e.g. NGOs, IOs, academia)
- **projects** – Data products, platforms, or initiatives
- **themes** – Thematic areas associated with projects
- **types** – Higher-level categories of themes
- **organization_types** – Classification of organizations (e.g. NGO, IO, Academia)

### Relationship Tables

- **agency_project_funding** – Links agencies to projects
- **agency_organization_funding** – Links agencies to organizations
- **organization_project** – Links organizations to projects
- **project_themes** – Links projects to thematic areas

## Data Characteristics

- The dataset is **relational** and requires joining across tables
- Funding relationships are **binary** (no monetary amounts at project level)
- Organization-level budget fields are included where available:
  - `estimated_budget`
  - `programme_budget`

- Data coverage varies across entities and fields
- Some fields may be incomplete or inconsistently populated

## Analytical Notes

- Relationships (who funds whom, and how actors connect) are central to the dataset
- Budget data is indicative and may not be complete or comparable across organizations
- Countries may include both geographic entities and institutional actors
- Themes and types provide a hierarchical view of areas of work

## Data Limitations

- No direct funding amounts at the project level
- Budget information is partial and sourced from different references
- The dataset represents a snapshot and may not capture all actors or relationships
- Missing values indicate unavailable or unverified information

## Source

Maintained by the **Complex Risk Analytics Fund (CRAF’d)**

Learn more at [https://crafd.io](https://crafd.io)

---

# Data Dictionary

## countries

- `id` – Unique identifier for the country or entity
- `name` – Name of the country or entity

## donors

- `id` – Unique identifier for the donor
- `name` – Name of the donor
- `country_id` – Reference to the donor’s country (links to `countries.id`)

## agencies

- `id` – Unique identifier for the agency
- `name` – Name of the agency
- `website` – Agency website (if available)
- `donor_id` – Reference to the donor (links to `donors.id`)
- `country_id` – Reference to the agency’s country (links to `countries.id`)

## organizations

- `id` – Unique identifier for the organization
- `org_key` – Internal key or short identifier
- `full_name` – Full name of the organization
- `short_name` – Abbreviated name (if available)
- `website` – Organization website
- `description` – Description of the organization and its work
- `organization_type_id` – Type of organization (links to `organization_types.id`)
- `country_id` – Country associated with the organization (links to `countries.id`)
- `estimated_budget` – Estimated annual budget (if available)
- `programme_budget` – Programme-specific budget (if available)
- `funding_type` – Type of funding (e.g. voluntary, assessed)
- `budget_source` – Source of budget information
- `last_updated` – Date of last update for the record

## organization_types

- `id` – Unique identifier for the organization type
- `name` – Name of the organization type (e.g. NGO, IO, Academia)

## projects

- `id` – Unique identifier for the project or product
- `product_key` – Internal key or short identifier
- `name` – Name of the project
- `description` – Description of the project
- `website` – Project website (if available)
- `hdx_sohd` – Indicator related to HDX/SOHD classification (boolean)

## themes

- `id` – Unique identifier for the theme
- `theme_key` – Internal key for the theme
- `name` – Name of the theme
- `description` – Description of the theme
- `type_id` – Reference to higher-level category (links to `types.id`)

## types

- `id` – Unique identifier for the theme category
- `name` – Name of the category (e.g. Data Sets & Commons, Crisis Analytics & Insights)

## agency_project_funding

- `id` – Unique identifier for the relationship
- `agency_id` – Reference to the agency (links to `agencies.id`)
- `project_id` – Reference to the project (links to `projects.id`)

## agency_organization_funding

- `id` – Unique identifier for the relationship
- `agency_id` – Reference to the agency (links to `agencies.id`)
- `organization_id` – Reference to the organization (links to `organizations.id`)

## organization_project

- `id` – Unique identifier for the relationship
- `organization_id` – Reference to the organization (links to `organizations.id`)
- `project_id` – Reference to the project (links to `projects.id`)

## project_themes

- `id` – Unique identifier for the relationship
- `project_id` – Reference to the project (links to `projects.id`)
- `theme_id` – Reference to the theme (links to `themes.id`)

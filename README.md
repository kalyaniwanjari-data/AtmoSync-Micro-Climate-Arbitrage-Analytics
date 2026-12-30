# AtmoSync – Micro-Climate Arbitrage Analytics

## Project Overview

AtmoSync is an IoT-powered analytics platform designed to monitor micro-climate conditions inside agricultural shipping containers.

It collects temperature, humidity, and vibration data to identify environmental changes that may increase the risk of commodity spoilage during transportation.

The platform combines real-time sensor data, historical commodity pricing, and data analytics to identify potential spoilage arbitrage opportunities and support better shipment rerouting decisions.

## Problem Statement

Traditional supply chain analytics rely on standard transit times and general weather forecasts. They often fail to identify sudden environmental changes inside individual shipping containers.

These changes can reduce agricultural product quality and cause financial losses.

AtmoSync aims to address this challenge through container-level monitoring and data-driven analytics.

## Project Objectives

- Monitor container temperature, humidity, and vibration.
- Generate and stream simulated IoT sensor data.
- Store raw sensor and commodity pricing data.
- Clean and transform data using dbt and SQL.
- Calculate estimated spoilage risk.
- Identify potential arbitrage opportunities.
- Visualize container health and financial insights.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | IoT sensor data simulation |
| Apache Kafka | Real-time data streaming |
| Snowflake | Cloud data warehouse |
| dbt Core | Data transformation |
| SQL | Analytics and calculations |
| Apache Superset | Business intelligence dashboard |
| Git & GitHub | Version control |

## Key Modules

1. Streaming Ingestion
2. Cloud Data Warehouse
3. ELT Data Transformation
4. Spoilage Arbitrage Analytics
5. Interactive BI Dashboard
6. Automated Alerts

## Development Roadmap

- Week 1: IoT simulator, Kafka and Snowflake setup.
- Week 2: dbt transformations and initial dashboards.
- Week 3: Spoilage arbitrage calculations and at-risk container monitoring.
- Week 4: Automation, dashboard refinement and final review.

## Project Status

🚧 Under Development

## Disclaimer

This project uses simulated IoT sensor readings and mock commodity pricing data for demonstration and educational purposes. Spoilage risk and arbitrage values are analytical estimates, not guaranteed commercial outcomes.
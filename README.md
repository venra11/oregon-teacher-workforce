# Oregon Teacher Workforce Analysis

## Overview
Data pipeline and analysis system for Oregon teacher workforce research.

## Project Structure
- scrapers/ - Containerized data collection scripts
- database/ - PostgreSQL schema and migrations
- notebooks/ - Jupyter notebooks for analysis
- data/ - Local data storage (gitignored)
- docs/ - Documentation and data dictionary

## Setup Instructions
1. Clone this repository
2. Copy .env.example to .env and add your credentials
3. Run docker-compose up to start scrapers
4. Access Railway PostgreSQL for data analysis

## Data Sources
- NCES Common Core Data
- Bureau of Labor Statistics
- Oregon Department of Education

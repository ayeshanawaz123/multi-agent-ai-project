# Multi-Agent AI Project

## Overview
This project demonstrates a **Multi-Agent AI system** implemented in Python using open-source HuggingFace models.  
The system simulates a **manager-worker-agent hierarchy** to handle complex tasks efficiently without relying on paid APIs.

The concept is inspired by multi-agent systems in AI, where **tasks are delegated** between specialized agents to improve performance and modularity.

---

## Features
- **Manager Agent:** Oversees the task, delegates work, and combines results.
- **Worker Agent:** Handles subtasks such as data processing and reasoning.
- **Tool Integration:** Includes custom tools like travel time calculation.
- **Offline AI Reasoning:** Uses smaller free HuggingFace models; no paid API required.
- **Data Visualization:** Generates plots/maps for results using Plotly and GeoPandas.
- **Modular Architecture:** Easily extendable for adding more agents or tools.

---

## Tech Stack
- Python 3.10+
- HuggingFace Transformers (free models)
- Plotly (for plotting maps and visualizations)
- GeoPandas & Shapely (for spatial data handling)
- smolagents (for multi-agent framework)

---



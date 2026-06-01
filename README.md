# Generative AI Agentic Framework for Emotion Detection

This repository contains the code and workflows for: *"A Generative AI Agentic Framework for Detecting User Emotions in LLM-Transcribed Dialogue Data."*

## Project Overview
This project replaces traditional monolithic LLM emotion classification with a multi-agent framework built in **n8n**. It combines subjective LLM analysis with objective, Python-based metric agents to improve explainability and accuracy.

## Architecture
The framework operates on a multi-stage, parallel processing pipeline:

- **Orchestrator:** n8n
- **Core LLM Agent:** Google Gemini (Baseline zero-shot classification via API using a psychological arousal/valence rubric).
- **Metric Agents (Python):** Objective, non-LLM agents that extract hard data.
  - *Repetition Detection Agent:* Identifies conversational loops indicating frustration or confusion.
  - *Speech Rate Agent:* Categorizes word count over time to determine physiological arousal (Fast/Slow/Normal).
- **Specialist Agents (Conditional LLMs):** Deep-dive models triggered dynamically based on the Core LLM's initial guess. They provide a "second opinion" and an intensity score (1-10) for specific emotions:
  - Frustration Agent
  - Anger Agent
  - Joy Agent
  - Confusion Agent
  - Excitement Agent
  - Disappointment Agent
  - Neutral Agent
- **Synthesis Agent:** The final decision-maker. An LLM prompt programmed with a strict "Hierarchy of Evidence" to weigh the Core LLM, Metric Agents, and Specialist Agents, resolving conflicts and outputting a final explainable JSON result.

## Repository Structure
- `/workflow`: Contains the exported n8n `.json` workflows. You can import these directly into your own n8n instance.
- `/scripts`: Contains `scores.py` used to calculate Precision, Recall, and F1-scores using `scikit-learn`.
- `/data`: Contains the evaluation results and sample input structures.

## How to Use
1. Install [n8n](https://n8n.io/).
2. Import the JSON files from the `/workflows` folder into your n8n instance.
3. Add your own LLM API credentials in n8n.
4. Execute the workflow using the sample data structure.
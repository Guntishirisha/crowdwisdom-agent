# CrowdWisdomTrading Prediction AI Agent

## Overview
This project is a backend Python MVP built for the CrowdWisdomTrading internship assessment.

It demonstrates an agent-based workflow for prediction market research across Polymarket and Kalshi. The system can:
- collect trader data from multiple sources
- classify traders into niches such as politics, sports, weather, and crypto
- enrich event context
- answer chat-style questions from stored data
- record feedback as a minimal closed learning loop

## Features
- Polymarket trader agent
- Kalshi trader agent
- Niche classifier
- Event enrichment agent
- Chat agent over stored trader and event data
- Feedback loop with saved outcomes

## Project Structure
```text
crowdwisdom-agent/
├── app/
│   ├── agents/
│   │   ├── polymarket_agent.py
│   │   ├── kalshi_agent.py
│   │   ├── classifier_agent.py
│   │   ├── enrichment_agent.py
│   │   ├── chat_agent.py
│   │   └── feedback_agent.py
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── models.py
│   ├── ranking.py
│   └── storage.py
├── data/
│   ├── traders.json
│   ├── events.json
│   └── feedback.json
├── sample_outputs/
├── tests/
├── requirements.txt
├── .env.example
└── README.md
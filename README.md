# AI-Driven Personal Finance Budgeter

## ❓ Why This Project Exists
Most IT professionals and middle-class salary earners suffer from "leaky wallet syndrome." Despite earning well, money mysteriously disappears by the 20th of every month. Manual budget logging is exhausting and eventually abandoned. This repository introduces an automated, rule-based AI parsing mechanism to solve personal cash-flow visibility gaps without overhead.

## 💡 What It Does
This script simulates a background text-processing tier that could sit directly on incoming bank SMS alerts or banking logs. 

* **Smart Categorization (Semantic Rules):** Automatically reads text logs and assigns spending into **Essentials** (Rent/Bills), **Savings** (SIP/Mutual Funds), or **Lifestyle** (Dining/Entertainment).
* **Dynamic Risk Evaluation:** Continuously computes cumulative spends against standard financial rules (50-30-20 budget framework).
* **Early Warning Indicators:** Instantly tags spending vectors as `SAFE`, `WARNING` (approaching 85% capacity), or `CRITICAL BREACH` to immediately lock down unnecessary expenditures.

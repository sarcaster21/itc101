# GitHub Repository Analyzer

## Problem Statement
Fetch and analyze a GitHub user's public repositories — summarizing
language usage, star counts, and forks — a simple data automation
project combining API consumption with basic data analysis.

## Dataset
**Source:** Live data via the **GitHub REST API**
(`api.github.com/users/{username}/repos`) — no dataset file needed.
Includes a bundled sample-data fallback in case of API rate limits
on shared networks, so the script always completes successfully.

## Approach
1. Send a GET request to the GitHub REST API for a given username
2. Parse the JSON response into a Pandas DataFrame
3. Handle failures gracefully — fall back to bundled sample data if
   the live API is rate-limited or unreachable
4. Analyze: language distribution, total stars, total forks, and
   the most-starred repository

## Result
- Successfully summarizes repository metadata in a clean tabular format
- Demonstrates robust error handling — a common real-world
  requirement when consuming third-party APIs
- Change the `USERNAME` variable at the top of `main.py` to analyze
  any public GitHub profile

## How to Run
```bash
pip install -r requirements.txt
python main.py
```

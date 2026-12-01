"""
GitHub Repository Analyzer
Fetches a GitHub user's public repositories via the GitHub REST
API and analyzes language usage and star distribution.
Falls back to sample data if the API rate limit is hit (common on
shared/cloud IPs), so the script always runs successfully.
"""

import requests
import pandas as pd
from collections import Counter

USERNAME = "Kool-kartikey"  # change to any public GitHub username

# --- Sample fallback data (used only if live API call fails) ---
SAMPLE_DATA = [
    {"name": "RAG-BASED-INFORMATION-RETRIEVAL-SYSTEM", "language": "Python",
     "stargazers_count": 0, "forks_count": 0},
    {"name": "sample-repo-1", "language": "TypeScript",
     "stargazers_count": 2, "forks_count": 1},
    {"name": "sample-repo-2", "language": "Python",
     "stargazers_count": 5, "forks_count": 0},
]


def fetch_repos(username):
    """Fetch public repos for a GitHub user. Falls back to sample data
    if the API call fails (e.g., rate limit exceeded)."""
    url = f"https://api.github.com/users/{username}/repos"
    headers = {"User-Agent": "ml-mini-project", "Accept": "application/vnd.github.v3+json"}
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.json(), True
    except Exception as e:
        print(f"[Live API unavailable: {e}]")
        print("[Using bundled sample data instead]\n")
        return SAMPLE_DATA, False


def analyze(repos):
    df = pd.DataFrame(repos)[["name", "language", "stargazers_count", "forks_count"]]
    df["language"] = df["language"].fillna("Unknown")

    print("Repository Summary:")
    print(df.to_string(index=False))

    lang_counts = Counter(df["language"])
    print("\nLanguage Distribution:")
    for lang, count in lang_counts.most_common():
        print(f"  {lang}: {count} repo(s)")

    print(f"\nTotal Stars: {df['stargazers_count'].sum()}")
    print(f"Total Forks: {df['forks_count'].sum()}")
    print(f"Most Starred Repo: {df.loc[df['stargazers_count'].idxmax(), 'name']}")


if __name__ == "__main__":
    repos, is_live = fetch_repos(USERNAME)
    source = "Live GitHub API" if is_live else "Sample fallback data"
    print(f"Data source: {source}")
    print(f"Analyzing repos for user: {USERNAME}\n")
    analyze(repos)

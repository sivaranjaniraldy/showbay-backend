import httpx

GITHUB_API_BASE = "https://api.github.com/repos"

def fetch_github_repo(owner: str, repo_name: str):
    url = f"{GITHUB_API_BASE}/{owner}/{repo_name}"
    try:
        response = httpx.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        return {
            "stars": data.get("stargazers_count", 0),
            "forks": data.get("forks_count", 0),
            "language": data.get("language", ""),
            "description": data.get("description", "")
        }
    except httpx.HTTPStatusError:
        return None
    except httpx.RequestError:
        return None

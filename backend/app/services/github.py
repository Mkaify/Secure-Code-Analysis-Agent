import requests

def fetch_github_code(url: str) -> str:
    """
    Converts a standard GitHub blob URL to a raw format and fetches the text.
    Example input: https://github.com/user/repo/blob/main/file.py
    """
    if "github.com" in url and "/blob/" in url:
        # Convert to raw text URL format
        url = url.replace("github.com", "raw.githubusercontent.com").replace("/blob/", "/")
    
    response = requests.get(url)
    
    if response.status_code == 200:
        return response.text
    else:
        raise Exception(f"Failed to fetch code from GitHub. HTTP Status: {response.status_code}")
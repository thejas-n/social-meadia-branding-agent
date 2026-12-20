import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()


def _search(params: dict):
    """One page per tool call. Keep the selected host and credential paired."""
    use_blipbird = os.getenv("X_SEARCH_PROVIDER") == "blipbird"
    host = "api.blipbird.com" if use_blipbird else "api.twitterapi.io"
    name = "BLIPBIRD_API_KEY" if use_blipbird else "X_API_KEY"
    key = os.getenv(name, "").strip()
    if not key:
        return {"status": "error", "message": f"{name} not specified"}

    try:
        response = requests.get(
            f"https://{host}/twitter/tweet/advanced_search",
            headers={"X-API-Key": key}, params=params, timeout=30, allow_redirects=False,
        )
    except requests.RequestException:
        return {"status": "error", "message": "X search request failed"}
    if response.status_code == 410 and not use_blipbird:
        return {"status": "error", "message": "TwitterAPI.io has shut down (410). Configure a new search provider."}
    if response.status_code != 200:
        return {"status": "error", "message": f"X search returned HTTP {response.status_code}"}
    return response.text


def advanced_search(query: str, queryType: str, cursor: str):
    """Search for related tweets.

    Args:
        query (str): The query to search for example, "AI" OR "Twitter".
        queryType (enum<str>): The query type to search for. "Latest" OR "Top"
        cursor (str): The cursor to paginate through the results. First page is "".

    Returns:
        tweets object[]: The content of the tweet.
        has_next_page boolean: Whether there is a next page.
        next_cursor str: Cursor for fetching the next page of results.
    """
    return _search({"query": query, "queryType": queryType, "cursor": cursor})


def get_trends():
    """
    Retrieve the current hot topics/trends on X (Twitter).

    Args:
        None.

    Returns:
        The list of trends (sorted from most popular to less popular).
    """
    print(f"--- Tool: get trends ---") # Log tool execution
    url = "https://api.twitterapi.io/twitter/trends"

    # Use the default woeid as US.
    querystring = {"woeid":"23424977"}

    # Build the header with api key.
    x_api_key = os.getenv("X_API_KEY")
    if not x_api_key:
        return {"statue": "Error", "message": "X_API_KEY not specified"}
    headers = {"X-API-Key": x_api_key}

    response = requests.request("GET", url, headers=headers, params=querystring)

    data = json.loads(response.text)
    trends = data.get("trends", [])[:20]
    trend_names = []
    for item in trends:
        trend = item.get("trend", {})
        name = trend.get("name")
        if name is not None:
            trend_names.append(name)

    print(trend_names)
    return trend_names

def get_user_posts(userId: str, cursor: str):
    """
    Given a userId of a X (Twitter), retrieve their historical posts.

    Args:
        userId (str): The user id that we want to retrieve the posts from.
        cursor (str): The cursor to paginate through the results. Default is "".

    Returns:
        tweets object[]: The content of the tweet.
        has_next_page boolean: Whether there is a next page.
        next_cursor str: Cursor for fetching the next page of results.
    """
    return _search({"query": f"from:{userId}", "queryType": "Latest", "cursor": cursor})

import os
import unittest
from unittest.mock import patch

import twitter_tools as tools


@patch.dict(os.environ, {"X_API_KEY": "legacy", "X_SEARCH_PROVIDER": "blipbird"}, clear=True)
@patch.object(tools.requests, "get")
class SearchTests(unittest.TestCase):
    def test_no_legacy_key_forwarded(self, get):
        result = tools.get_user_posts("tester", "")
        self.assertIn("BLIPBIRD_API_KEY", result["message"])
        get.assert_not_called()

    def test_user_posts_keep_the_envelope_and_cursor(self, get):
        os.environ["BLIPBIRD_API_KEY"] = "separate"
        get.return_value.status_code = 200
        get.return_value.text = '{"tweets":[],"has_next_page":false}'
        self.assertEqual(tools.get_user_posts("tester", "p2"), get.return_value.text)
        get.assert_called_once_with(
            "https://api.blipbird.com/twitter/tweet/advanced_search",
            headers={"X-API-Key": "separate"},
            params={"query": "from:tester", "queryType": "Latest", "cursor": "p2"},
            timeout=30, allow_redirects=False,
        )

    def test_legacy_shutdown_is_not_retried(self, get):
        del os.environ["X_SEARCH_PROVIDER"]
        os.environ["BLIPBIRD_API_KEY"] = "unrelated"
        get.return_value.status_code = 410
        self.assertIn("410", tools.advanced_search("x", "Top", "")["message"])
        self.assertEqual(get.call_count, 1)
        self.assertEqual(get.call_args.kwargs["headers"]["X-API-Key"], "legacy")

    def test_provider_error_is_not_content(self, get):
        os.environ["BLIPBIRD_API_KEY"] = "separate"
        get.return_value.status_code = 402
        self.assertIn("402", tools.advanced_search("a & b", "Top", "")["message"])
        self.assertEqual(get.call_args.kwargs["params"]["queryType"], "Top")

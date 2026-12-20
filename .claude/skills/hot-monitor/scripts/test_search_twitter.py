import os
import unittest
from unittest.mock import Mock, patch

import search_twitter as reader


@patch.dict(os.environ, {"TWITTER_API_KEY": "legacy"}, clear=True)
class ReaderTests(unittest.TestCase):
    @patch("requests.get")
    def test_three_commands(self, get):
        os.environ.update(X_READER="blipbird", BLIPBIRD_API_KEY="selected")
        get.return_value = Mock(status_code=200)
        get.return_value.json.side_effect = [
            {"data": {"tweets": [{"id": "7", "author": {"userName": "demo"}}]}},
            {"trends": [{"name": "topic"}]},
            {"tweets": [], "has_next_page": True, "next_cursor": "next"},
        ]
        self.assertEqual(reader.get_user_tweets("demo")[0]["author"]["username"], "demo")
        self.assertEqual(reader.get_trends()[0]["name"], "topic")
        self.assertEqual(reader.fetch_page("topic", "Latest", "page"), ([], "next"))
        self.assertEqual(get.call_args.kwargs["params"]["cursor"], "page")
        for call in get.call_args_list:
            self.assertTrue(call.args[0].startswith("https://api.blipbird.com/twitter/"))
            self.assertEqual(call.kwargs["headers"]["X-API-Key"], "selected")
            self.assertFalse(call.kwargs["allow_redirects"])

    @patch("requests.get")
    def test_no_legacy_fallback(self, get):
        os.environ["X_READER"] = "blipbird"
        with self.assertRaisesRegex(SystemExit, "BLIPBIRD_API_KEY"):
            reader.get_trends()
        get.assert_not_called()

    @patch("requests.get")
    def test_discontinued_search_stops_before_latest(self, get):
        get.return_value = Mock(status_code=410)
        with self.assertRaisesRegex(SystemExit, "410 Gone"):
            reader.search_twitter("demo")
        get.assert_called_once()
        self.assertEqual(get.call_args.kwargs["headers"]["X-API-Key"], "legacy")

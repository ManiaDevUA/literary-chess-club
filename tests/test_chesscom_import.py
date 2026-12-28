import unittest
from unittest.mock import patch
from email.message import Message

from chesscom_import import normalize_username, fetch_profile, download_avatar_data


class ChessComImportTests(unittest.TestCase):
    def test_accepts_username_and_profile_url(self):
        self.assertEqual(normalize_username('Hikaru'), 'hikaru')
        self.assertEqual(
            normalize_username('https://www.chess.com/member/Hikaru?ref=home'),
            'hikaru',
        )

    def test_rejects_non_chesscom_url(self):
        with self.assertRaises(ValueError):
            normalize_username('https://example.com/member/hikaru')

    def test_rejects_path_without_member(self):
        with self.assertRaises(ValueError):
            normalize_username('https://www.chess.com/play/online')

    def test_fetches_profile_and_stats_sequentially_and_drops_ru(self):
        profile = {
            'username': 'HiKaRu',
            'avatar': 'https://images.chesscomfiles.com/uploads/avatar.jpeg',
            'country': 'https://api.chess.com/pub/country/RU',
        }
        stats = {
            'chess_rapid': {'last': {'rating': 1888}},
            'chess_blitz': {'last': {'rating': 2777}},
            'chess_bullet': {'last': {'rating': 2901}},
            'chess_daily': {'last': {'rating': 1640}},
        }
        with patch('chesscom_import._request_json', side_effect=[profile, stats]) as request:
            data = fetch_profile('hikaru')
        self.assertEqual(request.call_count, 2)
        self.assertTrue(request.call_args_list[0].args[0].endswith('/player/hikaru'))
        self.assertTrue(request.call_args_list[1].args[0].endswith('/player/hikaru/stats'))
        self.assertEqual(data['country'], '')
        self.assertEqual(data['ratings']['rapid'], 1888)
        self.assertEqual(data['name'], 'HiKaRu')
        self.assertFalse(data['avatar_url'] == '')

    def test_ignores_avatar_from_untrusted_host(self):
        profile = {
            'username': 'sampleplayer',
            'avatar': 'https://example.com/avatar.png',
            'country': 'https://api.chess.com/pub/country/US',
        }
        with patch('chesscom_import._request_json', side_effect=[profile, {'chess_rapid': {'last': {'rating': 1400}}}]):
            data = fetch_profile('sampleplayer')
        self.assertEqual(data['avatar_url'], '')
        self.assertEqual(data['country'], 'US')

    def test_downloads_avatar_and_embeds_it_as_local_data(self):
        class FakeResponse:
            def __init__(self):
                self.headers = Message()
                self.headers['Content-Type'] = 'image/jpeg'
            def __enter__(self): return self
            def __exit__(self, *args): return False
            def read(self, amount=-1): return b'jpeg-bytes'
            def geturl(self): return 'https://images.chesscomfiles.com/avatar.jpg'

        with patch('chesscom_import.urlopen', return_value=FakeResponse()):
            media = download_avatar_data('https://images.chesscomfiles.com/avatar.jpg')
        self.assertTrue(media.startswith('data:image/jpeg;base64,'))

    def test_avatar_redirect_to_another_host_is_rejected(self):
        class FakeResponse:
            headers = Message()
            def __enter__(self): return self
            def __exit__(self, *args): return False
            def read(self, amount=-1): return b'not-accepted'
            def geturl(self): return 'https://example.com/avatar.jpg'

        with patch('chesscom_import.urlopen', return_value=FakeResponse()):
            media = download_avatar_data('https://images.chesscomfiles.com/avatar.jpg')
        self.assertEqual(media, '')


if __name__ == '__main__':
    unittest.main()

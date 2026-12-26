import json
import pathlib
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
JQ = ROOT / "ngrok_latest/rootfs/usr/share/ngrok/config.jq"

class ConfigTests(unittest.TestCase):
    def generate(self, options):
        proc = subprocess.run(
            ["jq", "-e", "-f", str(JQ)],
            input=json.dumps(options), text=True, capture_output=True
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return json.loads(proc.stdout)

    def rejected(self, options):
        proc = subprocess.run(
            ["jq", "-e", "-f", str(JQ)],
            input=json.dumps(options), text=True, capture_output=True
        )
        self.assertNotEqual(proc.returncode, 0)

    def test_tracker_tcp_and_region(self):
        conf = self.generate({
            "auth_token": "fixture-token", "region": "eu",
            "tunnels": [
                {"name": "tracker-one", "proto": "tcp", "addr": "5002"},
                {"name": "tracker-two", "proto": "tcp", "addr": "5013"}
            ]
        })
        self.assertEqual(conf["version"], "3")
        self.assertEqual(conf["agent"]["connect_url"], "connect.eu.ngrok-agent.com:443")
        self.assertEqual(conf["tunnels"]["tracker-one"], {"proto": "tcp", "addr": "172.30.32.1:5002"})
        self.assertEqual(conf["tunnels"]["tracker-two"]["addr"], "172.30.32.1:5013")
        self.assertFalse(conf["agent"]["update_check"])
        self.assertNotIn("endpoints", conf)

    def test_reserved_tcp_and_metadata(self):
        conf = self.generate({
            "auth_token": "fixture-token", "region": "auto",
            "tunnels": [{"name": "receiver", "proto": "tcp", "addr": "traccar:5002",
                         "remote_addr": "1.tcp.example.org:12345", "metadata": "test"}]
        })
        self.assertNotIn("connect_url", conf["agent"])
        self.assertEqual(conf["tunnels"]["receiver"]["remote_addr"], "1.tcp.example.org:12345")
        self.assertEqual(conf["tunnels"]["receiver"]["metadata"], "test")

    def test_http_options_escaping(self):
        token = 'token"with\\quote'
        conf = self.generate({
            "auth_token": token,
            "tunnels": [{"name": "web", "proto": "http", "addr": "homeassistant:8123",
                         "auth": "alice:pass:word123", "inspect": False, "metadata": 'a"b'}]
        })
        self.assertEqual(conf["agent"]["authtoken"], token)
        self.assertEqual(conf["tunnels"]["web"]["basic_auth"], ["alice:pass:word123"])
        self.assertIs(conf["tunnels"]["web"]["inspect"], False)
        self.assertEqual(conf["tunnels"]["web"]["metadata"], 'a"b')

    def test_modern_endpoint(self):
        conf = self.generate({
            "auth_token": "fixture-token", "endpoints": [
                {"name": "public-tcp", "url": "tcp://1.tcp.example.org:12345",
                 "upstream": "tcp://traccar:5002", "binding": "public"}
            ]
        })
        self.assertEqual(conf["endpoints"][0]["bindings"], ["public"])
        self.assertEqual(conf["endpoints"][0]["upstream"]["url"], "tcp://traccar:5002")
        self.assertNotIn("tunnels", conf)

    def test_reject_invalid_configs(self):
        candidates = [
            {"auth_token": "", "tunnels": [{"name": "x", "proto": "tcp", "addr": "1"}]},
            {"auth_token": "fixture-token", "tunnels": []},
            {"auth_token": "fixture-token", "tunnels": [{"name": "a", "proto": "udp", "addr": "22"}]},
            {"auth_token": "fixture-token", "tunnels": [{"name": "a", "proto": "tcp", "addr": "70000"}]},
            {"auth_token": "fixture-token", "tunnels": [{"name": "a", "proto": "tcp", "addr": "22", "auth": "user:password123"}]},
            {"auth_token": "fixture-token", "tunnels": [{"name": "a", "proto": "tcp", "addr": "22"},
                                                         {"name": "a", "proto": "tcp", "addr": "23"}]},
            {"auth_token": "fixture-token", "endpoints": [{"name": "a", "url": "not-a-url", "upstream": "22"}]},
            {"auth_token": "fixture-token", "tunnels": [{"name": "a", "proto": "tcp", "addr": "hello world"}]}
        ]
        for options in candidates:
            with self.subTest(options=options):
                self.rejected(options)

if __name__ == "__main__":
    unittest.main()

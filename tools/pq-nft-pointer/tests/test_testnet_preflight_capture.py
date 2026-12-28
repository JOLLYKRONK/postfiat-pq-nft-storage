import importlib.util
import json
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CAPTURE_PATH = ROOT / "tools/pq-nft-pointer/testnet_preflight_capture.py"

spec = importlib.util.spec_from_file_location("testnet_preflight_capture", CAPTURE_PATH)
cap = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(cap)


class MockRpcHandler(BaseHTTPRequestHandler):
    chain_id = "postfiat-testnet-1"
    log_message = lambda self, *a, **k: None

    def do_POST(self):
        n = int(self.headers.get("Content-Length", "0"))
        req = json.loads(self.rfile.read(n).decode("utf-8"))
        method = req["method"]
        if method == "status":
            result = {
                "chain_id": self.chain_id,
                "genesis_hash": "a" * 96,
                "protocol_version": 1,
                "build_git_revision": "deadbeef",
                "build_profile": "release",
                "block_height": 14596,
                "state_root": "b" * 96,
                "validator_count": 6,
                "voting_enabled": False,
                "scheduled_activation_height": 123,
            }
        elif method == "validators":
            result = {"validators": [{"node_id": "validator-0"}]}
        elif method == "server_info":
            result = {"revision": "deadbeef"}
        elif method == "account_tx_index_status":
            result = {"index_usable": True, "disk_index_usable": True}
        else:
            result = {}
        out = json.dumps({"version": "postfiat-local-rpc-v1", "id": method, "ok": True, "result": result, "error": None}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(out)))
        self.end_headers()
        self.wfile.write(out)


class PreflightCaptureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), MockRpcHandler)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def test_capture_accepts_matching_chain(self):
        MockRpcHandler.chain_id = "postfiat-testnet-1"
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "capture.json"
            rc = cap.main(["--rpc-url", f"http://127.0.0.1:{self.port}/l1v2/rpc",
                           "--expected-chain-id", "postfiat-testnet-1", "--out", str(out)])
            self.assertEqual(rc, 0)
            d = json.loads(out.read_text())
            self.assertTrue(d["live_probe_accepted"])
            self.assertTrue(d["chain_id_matches_expected"])
            self.assertEqual(d["summary"]["status"]["chain_id"], "postfiat-testnet-1")
            self.assertIn("scheduled_activation_height", d["summary"]["activation_fields_present"][0])
            self.assertEqual(d["summary"]["account_tx_index_status_result"]["index_usable"], True)

    def test_capture_refuses_wrong_chain(self):
        MockRpcHandler.chain_id = "postfiat-wan-devnet-2"
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "capture-stale.json"
            rc = cap.main(["--rpc-url", f"http://127.0.0.1:{self.port}/l1v2/rpc",
                           "--expected-chain-id", "postfiat-testnet-1", "--out", str(out)])
            self.assertEqual(rc, 1)
            d = json.loads(out.read_text())
            self.assertFalse(d["live_probe_accepted"])
            self.assertFalse(d["chain_id_matches_expected"])
            self.assertEqual(d["observed_chain_id"], "postfiat-wan-devnet-2")


if __name__ == "__main__":
    unittest.main()

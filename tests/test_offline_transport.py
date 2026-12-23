"""No Google session, live application or release key is needed."""
import base64
import json
from pathlib import Path
import socket
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from google_manager import windows_update
from google_manager.editor_tunnel import EditorListener


class TrustRootTests(unittest.TestCase):
    def test_actual_source_tree_uses_packaged_release_public_key(self):
        with self.assertRaises(InvalidSignature):
            windows_update.verified_manifest(b"{}", bytes(64), "0.0.0")

    def test_source_and_installer_use_their_own_key_locations(self):
        manifest = {"version": "1.2.3", "platform": "windows-x64",
                    "asset": windows_update.INSTALLER, "bundle_id": "com.heige.google-manager",
                    "sha256": "a" * 64, "size": 42}
        raw = json.dumps(manifest).encode()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "macos").mkdir()
            for frozen in (True, False):
                with self.subTest(frozen=frozen), patch.object(sys, "frozen", frozen, create=True), \
                        patch.object(windows_update, "ROOT", root):
                    private = Ed25519PrivateKey.generate()
                    key_path = (root if frozen else root / "macos") / "UpdatePublicKey.txt"
                    key_path.write_bytes(base64.b64encode(private.public_key().public_bytes_raw()))
                    self.assertEqual(windows_update.verified_manifest(
                        raw, private.sign(raw), "1.2.3"), manifest)
                    key_path.write_text("invalid")
                    with self.assertRaises(ValueError):
                        windows_update.verified_manifest(raw, private.sign(raw), "1.2.3")


class LoopbackChannel:
    def __init__(self):
        self.incoming, self.remote = socket.socketpair()
        self.remote.settimeout(3)
        self.finished = threading.Event()
        self.request = bytearray()
        self.shutdowns = 0

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.incoming.close()
        self.finished.set()

    def fileno(self):
        return self.incoming.fileno()

    def settimeout(self, timeout):
        self.incoming.settimeout(timeout)

    def recv(self, count):
        return self.incoming.recv(count)

    def sendall(self, data):
        self.incoming.sendall(data)

    def shutdown_write(self):
        self.shutdowns += 1
        self.incoming.shutdown(socket.SHUT_WR)


class LoopbackTransport:
    def __init__(self):
        self.channel = LoopbackChannel()

    def open_channel(self, *args, **kwargs):
        return self.channel

    def is_active(self):
        return True

    def close(self):
        self.channel.remote.close()
        self.channel.incoming.close()


class TransportTests(unittest.TestCase):
    def test_response_after_client_fin_is_read_in_full(self):
        transport = LoopbackTransport()
        channel = transport.channel
        listener = EditorListener(transport, 9000)
        self.addCleanup(listener.close)
        port = listener.server_address[1]
        with socket.create_connection(listener.server_address, timeout=3) as client:
            client.sendall(f"GET /unit HTTP/1.1\r\nHost: 127.0.0.1:{port}\r\n\r\n".encode())
            client.shutdown(socket.SHUT_WR)
            # Reply only after observing the end of the request. No timing race.
            with channel.remote as server:
                while chunk := server.recv(4096):
                    channel.request.extend(chunk)
                self.assertEqual(channel.shutdowns, 1)
                self.assertIn(b"GET /unit", channel.request)
                response = b"HTTP/1.1 200 OK\r\nContent-Length: 65537\r\n\r\n" + b"x" * 65537
                server.sendall(response)
                server.shutdown(socket.SHUT_WR)
                self.assertEqual(b"".join(iter(lambda: client.recv(16384), b"")), response)
        self.assertTrue(channel.finished.wait(3))

    def test_full_duplex_request_does_not_require_a_half_close(self):
        transport = LoopbackTransport()
        listener = EditorListener(transport, 9000)
        self.addCleanup(listener.close)
        port = listener.server_address[1]
        with socket.create_connection(listener.server_address, timeout=3) as client:
            client.sendall(f"GET /unit HTTP/1.1\r\nHost: 127.0.0.1:{port}\r\n\r\n".encode())
            self.assertIn(b"GET /unit", transport.channel.remote.recv(4096))
            transport.channel.remote.sendall(b"ok")
            self.assertEqual(client.recv(2), b"ok")

import unittest, tempfile, threading, os, json
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler
from unittest.mock import patch
import mesh_observe as m

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/v1/health":
            data = {"ok":True,"version":"3.9.8"}
        elif self.headers.get("Authorization") != "Bearer test-token":
            self.send_error(401); return
        elif self.path == "/api/v1/nodes":
            data = [{"id":"!123","lat":12,"lon":34,"name":"private","rssi":-90}]
        elif self.path.startswith("/api/v1/packets?"):
            data = {"packets":[{"rowid":1,"text":"private","raw":"abc","rssi":-95}],"next_since":1}
        elif self.path == "/api/v1/radios":
            data = [{"id":"A","ready":False,"node":{"lat":1}}]
        else:
            self.send_response(302); self.send_header("Location","http://example.invalid"); self.end_headers(); return
        self.send_response(200); self.end_headers(); self.wfile.write(json.dumps(data).encode())
    def log_message(self,*args): pass

class Tests(unittest.TestCase):
    def setUp(self):
        self.srv = HTTPServer(("127.0.0.1",0),Handler)
        self.th = threading.Thread(target=self.srv.serve_forever,daemon=True); self.th.start()
        self.tmp = tempfile.TemporaryDirectory()
        self.f = Path(self.tmp.name)/"token"; self.f.write_text("test-token"); self.f.chmod(0o600)
        self.env = patch.dict(os.environ,{"MESHEYE_PORT":str(self.srv.server_port),"MESHEYE_TOKEN_FILE":str(self.f)})
        self.env.start()
    def tearDown(self):
        self.env.stop(); self.srv.shutdown(); self.srv.server_close(); self.th.join(); self.tmp.cleanup()
    def test_health(self): self.assertEqual(m.observe("mesh_health_check")["physical_verification"],"UNKNOWN")
    def test_nodes(self): self.assertEqual(m.observe("mesh_nodes_discover")["data"],[{"id":"!123","rssi":-90}])
    def test_packets(self): self.assertEqual(m.observe("mesh_packets_observe")["data"],{"packets":[{"rowid":1,"rssi":-95}],"next_since":1})
    def test_radios(self): self.assertNotIn("node",m.observe("mesh_radios_list")["data"][0])
    def test_mutation_denied(self): self.assertRaises(ValueError,m.observe,"mesh_message_send")
    def test_bounds(self): self.assertRaises(ValueError,m.observe,"mesh_packets_observe",0,201)
    def test_missing_token(self):
        with patch.dict(os.environ,{"MESHEYE_TOKEN_FILE":""}): self.assertEqual(m.safe_observe("mesh_nodes_discover")["classification"],"UNKNOWN")
    def test_redirect_denied(self): self.assertEqual(m.safe_observe("mesh_network_health")["classification"],"UNKNOWN")
    def test_insecure_token_permissions(self):
        self.f.chmod(0o644)
        self.assertEqual(m.safe_observe("mesh_nodes_discover")["classification"],"UNKNOWN")

if __name__ == "__main__": unittest.main()

"""Minimal stdlib HTTP server exposing backend endpoints."""

from __future__ import annotations

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from urllib.parse import parse_qs, urlparse

from .main import SchoolCommerceService

service = SchoolCommerceService()


class Handler(BaseHTTPRequestHandler):
    def _write(self, status: int, payload: dict | list) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):  # noqa: N802
        parsed = urlparse(self.path)
        if parsed.path == "/health":
            return self._write(200, {"status": "ok"})
        if parsed.path == "/store/products":
            category = parse_qs(parsed.query).get("category", [None])[0]
            return self._write(200, service.list_products(category))
        if parsed.path.startswith("/fees/"):
            student_id = int(parsed.path.rsplit("/", 1)[-1])
            try:
                return self._write(200, service.get_fee(student_id))
            except KeyError as error:
                return self._write(404, {"error": str(error)})
        if parsed.path == "/admin/attendance":
            return self._write(200, service.list_attendance())
        if parsed.path == "/admin/grades":
            student_id = parse_qs(parsed.query).get("student_id", [None])[0]
            parsed_id = int(student_id) if student_id else None
            return self._write(200, service.list_grades(parsed_id))
        return self._write(404, {"error": "Not found"})

    def do_POST(self):  # noqa: N802
        length = int(self.headers.get("Content-Length", "0"))
        payload = json.loads(self.rfile.read(length) or b"{}")
        try:
            if self.path == "/store/checkout":
                return self._write(
                    200,
                    service.checkout(payload["student_id"], payload["product_ids"], payload["payment_method"]),
                )
            if self.path == "/fees/pay":
                return self._write(
                    200,
                    service.pay_fee(payload["student_id"], payload["amount"], payload["payment_method"]),
                )
            if self.path == "/admin/attendance":
                return self._write(200, service.mark_attendance(payload))
            if self.path == "/admin/grades":
                return self._write(200, service.save_grade(payload))
        except (ValueError, KeyError) as error:
            return self._write(400, {"error": str(error)})
        return self._write(404, {"error": "Not found"})


def run(port: int = 8000) -> None:
    server = HTTPServer(("0.0.0.0", port), Handler)
    print(f"Server running on http://0.0.0.0:{port}")
    server.serve_forever()


if __name__ == "__main__":
    run()

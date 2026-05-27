#!/usr/bin/env python3
"""Serve the coffee shop menu page locally over HTTP."""

from __future__ import annotations

import argparse
import socket
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

DEFAULT_PORT = 8000
DEFAULT_DIRECTORY = Path(".")
DEFAULT_HOST = "0.0.0.0"


def get_local_ip() -> str:
    """Return the best local IP address for the current network."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        try:
            sock.connect(("8.8.8.8", 80))
            return sock.getsockname()[0]
        except OSError:
            return "127.0.0.1"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Serve the menu.html page on your local network."
    )
    parser.add_argument(
        "--host",
        type=str,
        default=DEFAULT_HOST,
        help=f"Host to bind the server to (default: {DEFAULT_HOST}).",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=DEFAULT_PORT,
        help=f"Port to serve the site on (default: {DEFAULT_PORT}).",
    )
    parser.add_argument(
        "--directory",
        type=Path,
        default=DEFAULT_DIRECTORY,
        help="Directory to serve. Defaults to the current folder.",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    assert args.port > 0, "Port must be a positive number."

    directory = args.directory.resolve()
    if not directory.exists() or not directory.is_dir():
        raise FileNotFoundError(f"Directory not found: {directory}")

    handler = SimpleHTTPRequestHandler
    server_address = (args.host, args.port)
    httpd = HTTPServer(server_address, handler)

    local_ip = get_local_ip()
    print("Serving menu page from:")
    print(f"  Directory: {directory}")
    print(f"  Open in browser on this computer: http://localhost:{args.port}/menu.html")
    print(f"  Open on a phone on the same Wi-Fi: http://{local_ip}:{args.port}/menu.html")
    if args.host != "0.0.0.0":
        print(f"  Bound host: {args.host}")
    print("Press CTRL+C to stop the server.")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()

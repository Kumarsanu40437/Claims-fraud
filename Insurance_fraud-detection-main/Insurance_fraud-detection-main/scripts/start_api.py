#!/usr/bin/env python
"""Start the FastAPI server"""
import sys
import argparse

sys.path.insert(0, ".")

import uvicorn
from src import config


def main():
    parser = argparse.ArgumentParser(description="Start Fraud Detection API")
    parser.add_argument(
        "--host",
        type=str,
        default=config.API_HOST,
        help=f"API host (default: {config.API_HOST})",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=config.API_PORT,
        help=f"API port (default: {config.API_PORT})",
    )
    parser.add_argument(
        "--reload",
        action="store_true",
        help="Enable auto-reload on code changes",
    )

    args = parser.parse_args()

    print("=" * 60)
    print("STARTING FRAUD DETECTION API")
    print("=" * 60)
    print(f"Host: {args.host}")
    print(f"Port: {args.port}")
    print(f"API Docs: http://{args.host}:{args.port}/docs")
    print()

    uvicorn.run(
        "api.main:app",
        host=args.host,
        port=args.port,
        reload=args.reload,
    )


if __name__ == "__main__":
    main()

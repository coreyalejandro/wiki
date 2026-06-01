#!/bin/bash
# Start the Wiki MCP server
# Usage: bash ~/wiki/start.sh
# Runs on http://localhost:7771/mcp

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export WIKI_PATH="$SCRIPT_DIR"
cd "$SCRIPT_DIR"

echo "Starting Wiki MCP server at http://localhost:7771/mcp"
echo "Wiki path: $WIKI_PATH"
echo "Press Ctrl+C to stop."
echo ""

python3 "$SCRIPT_DIR/mcp_server.py"

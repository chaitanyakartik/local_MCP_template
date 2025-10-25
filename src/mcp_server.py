#!/usr/bin/env python3
"""
Simple Dice Roller MCP Server - Main server file
"""
import sys
import logging
from mcp.server.fastmcp import FastMCP

# --- Import your tools file ---
import dice_tools

# Configure logging to stderr
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    stream=sys.stderr
)
logger = logging.getLogger("dice-server")

# Initialize MCP server - NO PROMPT PARAMETER!
mcp = FastMCP("dice")

# === REGISTER TOOLS ===
# This is the key step: We pass our mcp and logger objects
# into the function provided by the dice_tools.py file.
dice_tools.register_all_tools(mcp, logger)


# === SERVER STARTUP ===
if __name__ == "__main__":
    logger.info("Starting Dice Roller MCP server...")
    
    try:
        # We run the mcp object that now has all the tools registered.
        mcp.run(transport='stdio')
    except Exception as e:
        logger.error(f"Server error: {e}", exc_info=True)
        sys.exit(1)
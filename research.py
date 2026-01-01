#!/usr/bin/env python3
"""
Quick wrapper to run company research using job_description.txt

Just edit job_description.txt and run:
    uv run python research.py
"""

import sys
import os

# Add src to path so we can import
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from deep_agents.run_researcher import main

if __name__ == "__main__":
    main()

# This file makes the "agents" folder a Python PACKAGE.
# 
# WHAT IS A PACKAGE?
# A package is just a folder that Python treats as a group of related files.
# Without this __init__.py file, Python won't let other files import from this folder.
#
# Think of it like a label on a box — it tells Python 
# "hey, this folder contains code you can use"
#
# This file can be empty, but we'll use it to make importing easier.

# These lines let us write:
#   from agents import run_pipeline
# Instead of the longer:
#   from agents.pipeline import run_pipeline

from agents.pipeline import run_pipeline

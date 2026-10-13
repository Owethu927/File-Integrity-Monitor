import argparse
import sys
import os
import scanner
import hasher
import config
from logger import audit_logger

def build_parser():
    parser = argparse.ArgumentParser(description=  "File Integrity Monitor")
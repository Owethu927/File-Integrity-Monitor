import argparse
import sys
import os
import scanner
import hasher
import config
from logger import audit_logger

def build_parser():
    parser = argparse.ArgumentParser(description=  "File Integrity Monitor")

    # Baseline flags
    parser.add_argument("--init", type=str, help="Initialize baseline for a target folder")
    parser.add_argument("--check", type=str, help="Check integrity of a target folder")

    # Utilities
    parser.add_argument("--hash", type=str, help="Compute SHA-256 hash for a single file")

    return parser

def main():
    parser = build_parser()
    args = parser.parse_args()


    #initialize Baseline
    if args.__init__:
        target = os.path.abspath(args.__init__)
        if not os.path.exists(target):
            print(f"Error: Folder '{target}' does not exist.")
            sys.exit(1)
        

        print(f"[*] Building baseline for: {target}")
        count = scanner.create_baseline(target)
        print(f"[+] Baseline complete! Processed {count} files.")

    #Check Integrity
    elif args.check:
        target = os.path.abspath(args.check)
        if not os.path.exists(target):
            print(f"Error: Folder '{target}' does not exist.")
            sys.exit(1)

        print(f"[*] Checking integrity for: {target}")
        results = scanner.check_integrity(target)
        
        print(f"\n--- Scan Results ---")
        print(f"Modified files : {len(results['modified'])}")
        print(f"New files      : {len(results['new'])}")
        print(f"Deleted files  : {len(results['deleted'])}") 
    #Hash Single File
    elif args.hash:
        target = os.path.abspath(args.hash)
        if not os.path.exists(target):
            print(f"Error: File '{target}' does not exist.")
            sys.exit(1)

        file_hash = hasher.compute_sha256(target)
        print(f"SHA-256 ({target}):\n{file_hash}")

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
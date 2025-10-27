import argparse
import jsondiff
import json
import warnings
import sys

def main():
    """TODO: Implement this function"""
    parser = argparse.ArgumentParser(description='Compare two JSON files and show differences')
    parser.add_argument('file1', help='First JSON file to compare')
    parser.add_argument('file2', help='Second JSON file to compare')
    parser.add_argument('--format', choices=['unified', 'context'], default='unified',
                       help='Output format for differences')
    
    args = parser.parse_args()
    
    try:
        # Read and parse first JSON file
        with open(args.file1, 'r') as f:
            json1 = json.load(f)
    except FileNotFoundError:
        print(f"Error: File '{args.file1}' not found", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in '{args.file1}': {e}", file=sys.stderr)
        sys.exit(1)
    
    try:
        # Read and parse second JSON file
        with open(args.file2, 'r') as f:
            json2 = json.load(f)
    except FileNotFoundError:
        print(f"Error: File '{args.file2}' not found", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in '{args.file2}': {e}", file=sys.stderr)
        sys.exit(1)
    
    # Compute the difference
    diff = jsondiff.diff(json1, json2)
    
    if not diff:
        print("No differences found")
        sys.exit(0)
    
    # Output the differences
    if args.format == 'unified':
        print(json.dumps(diff, indent=2))
    else:
        # Context format - show both original and modified
        print("Differences found:")
        print(json.dumps(diff, indent=2))


if __name__ == '__main__':
    main()

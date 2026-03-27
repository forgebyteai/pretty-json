#!/usr/bin/env python3
import json
import sys

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python3 print_json.py <input_file>', file=sys.stderr)
        sys.exit(1)

    input_file = sys.argv[1]
    try:
        with open(input_file, 'r') as f:
            data = json.load(f)
            print(json.dumps(data, indent=4, ensure_ascii=False))
    except FileNotFoundError:
        print(f'Error: {input_file} not found.', file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError:
        print(f'Error: Invalid JSON in {input_file}.', file=sys.stderr)
        sys.exit(1)

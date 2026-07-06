import re
from collections import defaultdict

def check_js_code(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    match = re.search(r'<script type="text/babel">(.*?)</script>', content, re.DOTALL)
    if not match:
        print("Error: Could not find <script type='text/babel'> block.")
        return

    script = match.group(1)
    
    # 1. Check for duplicate declarations of functions / constants / variables
    declarations = defaultdict(list)
    # Find patterns like const Name =, let Name =, function Name(
    lines = script.split('\n')
    for idx, line in enumerate(lines, 1):
        # strip comments
        line_clean = re.sub(r'\/\/.*', '', line)
        line_clean = re.sub(r'/\*.*?\*/', '', line_clean)
        
        # Match "const X =", "let X =", "var X =", "function X("
        decl_match = re.findall(r'\b(?:const|let|var|function)\s+([A-Za-z0-9_]+)\b', line_clean)
        for var_name in decl_match:
            # Skip common names or keywords if they aren't variable definitions
            if var_name in ('useState', 'useEffect', 'useMemo', 'useRef', 'ResponsiveContainer', 'BarChart', 'Bar', 'XAxis', 'YAxis', 'Tooltip', 'Legend', 'PieChart', 'Pie', 'Cell', 'AreaChart', 'Area', 'CartesianGrid', 'LineChart', 'Line'):
                continue
            declarations[var_name].append(idx)
            
    print("--- Checking duplicate declarations ---")
    duplicates_found = False
    for name, line_nums in declarations.items():
        if len(line_nums) > 1:
            print(f"Duplicate declaration of '{name}' at lines: {line_nums}")
            duplicates_found = True
    if not duplicates_found:
        print("No duplicate declarations found.")

    # 2. Check for mismatched JSX tags (simple checker)
    print("\n--- Checking JSX tags ---")
    # Let's extract all words that look like tags: <Tag or </Tag>
    # Note: we need to ignore things in comments and quotes
    # Also ignore standard JS comparison operators like "i < months"
    stack = []
    line_num = 1
    i = 0
    n = len(script)
    
    while i < n:
        if script[i] == '\n':
            line_num += 1
            i += 1
            continue
            
        # Skip JS comments
        if script[i:i+2] == '//':
            while i < n and script[i] != '\n':
                i += 1
            continue
        if script[i:i+2] == '/*':
            i += 2
            while i < n and script[i:i+2] != '*/':
                if script[i] == '\n':
                    line_num += 1
                i += 1
            i += 2
            continue
            
        # Skip strings to avoid matching tags in strings
        if script[i] in ("'", '"', '`'):
            quote = script[i]
            i += 1
            while i < n and script[i] != quote:
                if script[i] == '\\':
                    i += 2
                else:
                    if script[i] == '\n':
                        line_num += 1
                    i += 1
            i += 1
            continue

        # Look for tag start
        if script[i] == '<':
            # Check if it's a closing tag
            if script[i+1] == '/':
                # Match </TagName>
                match_tag = re.match(r'^</([A-Za-z0-9_]+)>', script[i:])
                if match_tag:
                    tag_name = match_tag.group(1)
                    if not stack:
                        print(f"Error: Unmatched closing tag '</{tag_name}>' at line {line_num}")
                    else:
                        top_tag, top_line = stack.pop()
                        if top_tag != tag_name:
                            print(f"Error: Mismatched tag '</{tag_name}>' at line {line_num} (matches '<{top_tag}>' at line {top_line})")
                    i += len(match_tag.group(0))
                    continue
            else:
                # Match <TagName ...> or <TagName>
                # Must start with a letter (to avoid i < length)
                match_tag = re.match(r'^<([A-Za-z][A-Za-z0-9_]*)(?:\s+[^>]*?)?(\s*/?)>', script[i:])
                if match_tag:
                    tag_name = match_tag.group(1)
                    is_self_closing = match_tag.group(2).strip() == '/'
                    
                    if not is_self_closing:
                        stack.append((tag_name, line_num))
                        
                    i += len(match_tag.group(0))
                    continue
        i += 1
        
    if stack:
        print(f"Error: {len(stack)} unclosed tags remaining:")
        for tag, line in stack:
            print(f"  Unclosed '<{tag}>' from line {line}")
    else:
        print("Success: All tags appear to be balanced.")

if __name__ == '__main__':
    check_js_code('C:/Users/sanvi/.gemini/antigravity/scratch/home-expense-tracker/index.html')

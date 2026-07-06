import re

def check_brackets(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find the babel script content
    match = re.search(r'<script type="text/babel">(.*?)</script>', content, re.DOTALL)
    if not match:
        print("Error: Could not find <script type='text/babel'> block.")
        return

    script_content = match.group(1)
    
    # Bracket matching
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    lines = script_content.split('\n')
    
    for line_idx, line in enumerate(lines, 1):
        for char_idx, char in enumerate(line):
            if char in '({[':
                stack.append((char, line_idx, char_idx, line))
            elif char in ')}]':
                if not stack:
                    print(f"Error: Unmatched closing character '{char}' at line {line_idx}, col {char_idx}: {line.strip()}")
                    return
                top, l_idx, c_idx, origin_line = stack.pop()
                if mapping[char] != top:
                    print(f"Error: Mismatched character '{char}' at line {line_idx}, col {char_idx} (matches '{top}' from line {l_idx}, col {c_idx}):")
                    print(f"  Opening line {l_idx}: {origin_line.strip()}")
                    print(f"  Closing line {line_idx}: {line.strip()}")
                    return

    if stack:
        char, l_idx, c_idx, origin_line = stack.pop()
        print(f"Error: Unmatched opening character '{char}' at line {l_idx}, col {c_idx}:")
        print(f"  {origin_line.strip()}")
    else:
        print("Success: All standard brackets are balanced.")

if __name__ == '__main__':
    check_brackets('C:/Users/sanvi/.gemini/antigravity/scratch/home-expense-tracker/index.html')

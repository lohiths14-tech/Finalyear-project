import json
import textwrap

def fix_e501(json_path):
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    files_to_fix = {}
    for d in data:
        fname = d['filename']
        row = d['location']['row'] - 1 # 0-indexed
        if fname not in files_to_fix:
            files_to_fix[fname] = []
        files_to_fix[fname].append(row)
        
    for fname, rows in files_to_fix.items():
        with open(fname, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            
        # We process from bottom to top so row indices don't change
        rows = sorted(list(set(rows)), reverse=True)
        
        for r in rows:
            line = lines[r]
            # Check if it's a long comment line like # ── ...
            if line.strip().startswith('#') and '─' in line and len(line) > 79:
                # truncate the ─ to make line exactly 79 chars
                excess = len(line) - 80 # keep \n
                if excess > 0:
                    lines[r] = line.replace('─' * (excess + 5), '─' * 5)
                    # if still long:
                    if len(lines[r]) > 80:
                        lines[r] = lines[r][:79] + '\n'
            # If it's a normal comment, we can wrap it
            elif line.strip().startswith('#') and not line.strip().startswith('# noqa') and len(line) > 79:
                indent = len(line) - len(line.lstrip())
                text = line.strip()[1:].strip()
                wrapped = textwrap.wrap(text, width=79 - indent - 2)
                if wrapped:
                    new_lines = [' ' * indent + '# ' + w + '\n' for w in wrapped]
                    lines[r:r+1] = new_lines
                    
        with open(fname, 'w', encoding='utf-8') as f:
            f.writelines(lines)

if __name__ == '__main__':
    fix_e501('e501.json')

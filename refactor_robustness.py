import re

with open('backend/app/quality/robustness.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

start_idx = -1
end_idx = -1
for i, line in enumerate(lines):
    if line.startswith('def apply_degradation('):
        start_idx = i
    if line.startswith('    return img') and start_idx != -1:
        end_idx = i
        break

def_body = "".join(lines[start_idx:end_idx+1])

# Replace the giant if-elif chain with a dictionary-based registry
registry_code = """
_DEGRADATIONS = {}

def _register_degradation(name):
    def decorator(func):
        _DEGRADATIONS[name] = func
        return func
    return decorator

"""

# Extract all conditions using regex
conditions = re.finditer(r'    (?:el)?if condition_name == "([^"]+)":\n((?:        .*\n|    (?:el)?if .*\n|        \n)+)', def_body)

extracted_funcs = ""
for match in conditions:
    name = match.group(1)
    body = match.group(2)
    # The body is indented 8 spaces. We need to decrease indentation by 4 spaces.
    body_lines = body.split('\n')
    new_body = []
    for l in body_lines:
        if l.startswith('        '):
            new_body.append(l[4:])
        elif l.strip() == '':
            new_body.append('')
        else:
            new_body.append(l)
    
    body_str = '\n'.join(new_body).rstrip()
    if body_str == '':
        continue
    
    # Needs math for rotation/tilt if math isn't imported
    if name == 'perspective_tilt' or name == 'rotation':
        pass
        
    func_code = f'''
@_register_degradation("{name}")
def _apply_{name}(img: np.ndarray, strength: float, rng, w: int, h: int) -> np.ndarray:
{body_str}
    return img
'''
    extracted_funcs += func_code


new_apply = """
def apply_degradation(
    image: np.ndarray,
    condition_name: str,
    strength: float,
    rng=None,
) -> np.ndarray:
    \"\"\"Apply a specific degradation at given strength (0–1).\"\"\"
    if rng is None:
        rng = np.random.default_rng()

    img = image.copy()
    h, w = img.shape[:2]
    
    func = _DEGRADATIONS.get(condition_name)
    if func is not None:
        return func(img, strength, rng, w, h)
    
    return img
"""

new_lines = lines[:start_idx] + [registry_code, extracted_funcs, new_apply] + lines[end_idx+1:]

with open('backend/app/quality/robustness.py', 'w', encoding='utf-8') as f:
    f.writelines("".join(new_lines))

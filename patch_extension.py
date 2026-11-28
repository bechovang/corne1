with open('corne_standalone_data.json', 'r', encoding='utf-8') as f:
    corne_json = f.read()

with open('split-keyboard-for-monkeytype/halcyon-monkeytype.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Line 2640 is 1-based, index 2639
# Find index of 'const DEMO_DATA'
start_idx = -1
end_idx = -1
for i, line in enumerate(lines):
    if line.startswith('const DEMO_DATA = {'):
        start_idx = i
    if start_idx != -1 and line.startswith('const CSS_TEXT ='):
        end_idx = i
        break

print(f'Replacing lines {start_idx} to {end_idx}')
new_lines = lines[:start_idx] + [f'const DEMO_DATA = {corne_json};\n'] + lines[end_idx:]

with open('split-keyboard-for-monkeytype/halcyon-monkeytype.js', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print('Updated halcyon-monkeytype.js with complete 42-key Corne layout!')

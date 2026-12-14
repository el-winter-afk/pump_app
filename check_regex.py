import re
with open('C:\\\\pump_app\\\\frontend\\\\src\\\\app\\\\App.tsx', 'r', encoding='utf-8') as f:
    content = f.read()
lines = content.split('\n')

# Find all / characters and their line numbers
for i, line in enumerate(lines):
    slashes = [m.start() for m in re.finditer(r'/', line)]
    if slashes:
        # Print the first 3 slashes per line
        contexts = []
        for pos in slashes[:3]:
            ctx = line[max(0,pos-3):min(len(line),pos+3)]
            contexts.append(f'p{pos}:{ctx}')
        print(f'Line {i+1}: {contexts}')
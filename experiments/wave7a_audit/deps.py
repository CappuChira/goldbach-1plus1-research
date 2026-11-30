import os, re, sys, json, collections

root = r'D:\hajimi\goldbach-work\lean'
target = 'Conjectures.Goldbach.FrontierNoSiegelZero'

imports = {}   # module -> list of imported modules
files = {}      # module -> path
lines = {}      # module -> line count

pat = re.compile(r'^\s*import\s+([A-Za-z0-9_.]+)\s*$')

for dirpath, dirnames, filenames in os.walk(root):
    if '.lake' in dirpath.split(os.sep):
        continue
    for fn in filenames:
        if not fn.endswith('.lean'):
            continue
        p = os.path.join(dirpath, fn)
        rel = os.path.relpath(p, root).replace(os.sep, '.')
        mod = rel[:-5]
        files[mod] = p
        try:
            txt = open(p, encoding='utf-8').read()
        except Exception as e:
            txt = ''
        lines[mod] = txt.count('\n') + (0 if txt.endswith('\n') else 1)
        imps = []
        for line in txt.split('\n'):
            m = pat.match(line)
            if m:
                imps.append(m.group(1))
        imports[mod] = imps

rev = collections.defaultdict(set)
for m, imps in imports.items():
    for i in imps:
        rev[i].add(m)

print(f'TOTAL project modules: {len(files)}')
print(f'target module present: {target in files}  lines={lines.get(target)}')

# transitive dependents
seen = set()
order = []
stack = [target]
while stack:
    cur = stack.pop()
    for d in sorted(rev.get(cur, ())):
        if d not in seen:
            seen.add(d)
            order.append(d)
            stack.append(d)

print(f'\nDIRECT dependents ({len(rev.get(target, ()))}):')
for d in sorted(rev.get(target, ())):
    print(f'  {d}  lines={lines[d]}')

print(f'\nTRANSITIVE dependents ({len(seen)}):')
tot = 0
for d in sorted(seen):
    print(f'  {d}  lines={lines[d]}')
    tot += lines[d]
print(f'TOTAL dependent lines (transitive, excluding target): {tot}')

# depth / chain info
print('\nIMPORT LINES OF TARGET:')
print('  ', imports.get(target))

# also: does anything import the target outside the lean dir? (not scanned here)

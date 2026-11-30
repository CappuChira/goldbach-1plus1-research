import sys, re, json

path = sys.argv[1]
src = open(path, encoding='utf-8').read()
lines = src.split('\n')

# ---- strip comments and strings, keeping line structure ----
def strip(src):
    out = []
    i = 0
    n = len(src)
    state = 'code'  # code, linecomment, blockcomment, string
    blockdepth = 0
    cur = []
    while i < n:
        c = src[i]
        if state == 'code':
            if src.startswith('/-', i):
                state = 'blockcomment'; blockdepth = 1
                cur.append('  ')
                i += 2
                continue
            if src.startswith('--', i):
                state = 'linecomment'
                cur.append('  ')
                i += 2
                continue
            if c == '"':
                state = 'string'
                cur.append('"')
                i += 1
                continue
            if c == '\n':
                out.append(''.join(cur)); cur = []
                i += 1
                continue
            cur.append(c)
            i += 1
        elif state == 'linecomment':
            if c == '\n':
                out.append(''.join(cur)); cur = []
                state = 'code'
            else:
                cur.append(' ')
            i += 1
        elif state == 'blockcomment':
            if src.startswith('/-', i):
                blockdepth += 1; cur.append('  '); i += 2; continue
            if src.startswith('-/', i):
                blockdepth -= 1; cur.append('  '); i += 2
                if blockdepth == 0:
                    state = 'code'
                continue
            if c == '\n':
                out.append(''.join(cur)); cur = []
            else:
                cur.append(' ')
            i += 1
        elif state == 'string':
            if c == '\\' and i + 1 < n:
                cur.append('  '); i += 2; continue
            if c == '"':
                state = 'code'; cur.append('"'); i += 1; continue
            if c == '\n':
                out.append(''.join(cur)); cur = []
            else:
                cur.append(' ')
            i += 1
    out.append(''.join(cur))
    return out

stripped = strip(src)

TOKENS = ['sorry', 'admit', 'axiom', 'opaque', 'unsafe', 'partial', 'native_decide',
          'ofReduceBool', 'implemented_by', 'extern', 'debug.skipKernelTC', 'sorryAx',
          'sorry_', 'Classical.arbitrary', 'Nonempty.some', 'by_contra', 'Classical.choice',
          'Quot.sound', 'trustCompiler', 'set_option', 'attribute [implemented_by]',
          'sorryAx', 'Lean.ofReduceBool', 'decide!', 'sleep', 'panic']

print('=== TOKEN COUNTS (comments/strings stripped) ===')
res = {}
for t in TOKENS:
    hits = []
    pat = re.compile(r'(?<![A-Za-z0-9_])' + re.escape(t) + r'(?![A-Za-z0-9_])')
    for idx, line in enumerate(stripped, start=1):
        if pat.search(line):
            hits.append((idx, lines[idx-1].rstrip()))
    if hits:
        res[t] = hits
        print(f'{t}: {len(hits)}')
print()
print('=== TOKEN HITS ===')
for t, hits in res.items():
    print(f'--- {t} ---')
    for idx, l in hits:
        print(f'  {idx}: {l.strip()[:220]}')
print()

# ---- declarations ----
DECL = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(private\s+|protected\s+|noncomputable\s+)*\b(theorem|lemma|def|abbrev|class|structure|instance|axiom|opaque|inductive|example|noncomputable def|partial def)\b')
print('=== DECLARATIONS ===')
decls = []
for idx, line in enumerate(stripped, start=1):
    m = re.match(r'^(\s*)(private\s+|protected\s+)?(noncomputable\s+)?(partial\s+)?(unsafe\s+)?(theorem|lemma|def|abbrev|class|structure|instance|axiom|opaque|inductive)\b\s*(.*)$', line)
    if m:
        kind = m.group(6)
        rest = m.group(7)
        mod = ' '.join(x for x in [m.group(2), m.group(3), m.group(4), m.group(5)] if x).strip()
        # name
        nm = re.match(r'^([^\s:({\[]+)', rest)
        name = nm.group(1) if nm else '?'
        decls.append((idx, kind, mod, name, lines[idx-1].rstrip()))
print(f'TOTAL DECLS: {len(decls)}')
for idx, kind, mod, name, raw in decls:
    print(f'{idx}\t{kind}\t{mod}\t{name}')

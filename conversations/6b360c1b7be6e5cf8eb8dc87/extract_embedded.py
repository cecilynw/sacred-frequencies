import re, hashlib, sys

def extract(path):
    s = open(path, encoding='utf-8').read()
    start = s.index('const html = `') + len('const html = `')
    end = s.rindex('`;')
    body = s[start:end]
    # unescape JS template literal escapes
    out = []
    i = 0
    n = len(body)
    while i < n:
        c = body[i]
        if c == '\\' and i + 1 < n:
            nxt = body[i+1]
            if nxt == '`':
                out.append('`'); i += 2; continue
            if nxt == '\\':
                out.append('\\'); i += 2; continue
            if nxt == '$':
                out.append('$'); i += 2; continue
            if nxt == 'n':
                out.append('\n'); i += 2; continue
            if nxt == 'r':
                out.append('\r'); i += 2; continue
            if nxt == 't':
                out.append('\t'); i += 2; continue
            # leave unknown escapes as-is
            out.append(c); out.append(nxt); i += 2; continue
        out.append(c); i += 1
    return ''.join(out)

for name in ['sacredApp', 'serveProtocol']:
    html = extract(f'/app/functions/{name}.ts')
    outp = f'local_embedded_{name}.html'
    open(outp, 'w', encoding='utf-8').write(html)
    print(name, len(html), hashlib.md5(html.encode('utf-8')).hexdigest())

for f in ['live_sacredApp.html', 'live_serveProtocol.html']:
    b = open(f, 'rb').read()
    print(f, len(b), hashlib.md5(b).hexdigest())

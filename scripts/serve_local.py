"""Serveur local qui sert le dépôt avec les mêmes adresses que Vercel (rewrites et redirections de vercel.json).

Sert à scripts/prerender.py et aux contrôles avant mise en ligne. Lancer d'abord `node scripts/build-en-pages.mjs`
pour que les pages anglaises et espagnoles existent.
    python3 scripts/serve_local.py [dossier du dépôt] [port]
"""
import json, mimetypes, os, re, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlsplit

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 8791
CONF = json.load(open(os.path.join(ROOT, 'vercel.json'), encoding='utf-8'))


def compile_rule(src):
    """Motifs Vercel : `:nom`, `:nom*` et groupes entre parenthèses (éventuellement imbriquées)."""
    names, out, i = [], '', 0
    while i < len(src):
        c = src[i]
        if c == '(':
            depth, j = 1, i + 1
            while depth and j < len(src):
                depth += (src[j] == '(') - (src[j] == ')'); j += 1
            names.append(str(len(names) + 1)); out += '(' + src[i + 1:j - 1] + ')'; i = j
        elif c == ':' and re.match(r'[A-Za-z_]', src[i + 1:i + 2] or ' '):
            m = re.match(r':([A-Za-z_]\w*)(\*)?', src[i:])
            names.append(m.group(1)); out += '(.*)' if m.group(2) else '([^/]+)'; i += m.end()
        else:
            out += re.escape(c); i += 1
    return re.compile('^' + out + '$'), names


def apply(rules, path):
    for rx, names, dest in rules:
        m = rx.match(path)
        if m:
            for n, v in zip(names, m.groups()):
                dest = dest.replace(':' + n + '*', v).replace(':' + n, v).replace('$' + n, v)
            return dest
    return None


REWRITES = [compile_rule(r['source']) + (r['destination'],) for r in CONF.get('rewrites', [])]
REDIRECTS = [compile_rule(r['source']) + (r['destination'],) for r in CONF.get('redirects', [])]


class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def do_GET(self):
        u = urlsplit(self.path); path = unquote(u.path)
        red = apply(REDIRECTS, path)
        if red:
            self.send_response(308); self.send_header('Location', red + ('?' + u.query if u.query else '')); self.end_headers(); return
        dest = urlsplit(apply(REWRITES, path) or path).path
        f = os.path.normpath(os.path.join(ROOT, dest.lstrip('/')))
        if not f.startswith(ROOT): self.send_error(403); return
        if os.path.isdir(f): f = os.path.join(f, 'index.html')
        if not os.path.isfile(f) and os.path.isfile(f + '.html'): f += '.html'
        if not os.path.isfile(f): self.send_error(404); return
        data = open(f, 'rb').read()
        self.send_response(200)
        self.send_header('Content-Type', mimetypes.guess_type(f)[0] or 'application/octet-stream')
        self.send_header('Content-Length', str(len(data))); self.end_headers(); self.wfile.write(data)

    do_HEAD = do_GET


if __name__ == '__main__':
    ThreadingHTTPServer(('127.0.0.1', PORT), H).serve_forever()

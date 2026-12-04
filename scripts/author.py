"""Authoring helper: write a lesson as compact Python, get schema-valid JSON.

Numeric and slider answers are computed from the `calc` expression, so the
number in the file always matches the arithmetic the validator re-checks.

    from author import *
    L = Lesson('2.1', 'Percentages that matter', 'objective', sources=[...])
    L.hook(slider(...)) ...
    L.write()

The output is plain content/unitN/<id>.json; this file is only a convenience
for writing it. Run `npm run validate -- <id>` after each lesson.
"""
from __future__ import annotations

import json
import math
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / 'content'


def _facts() -> dict:
    return json.loads((CONTENT / 'facts.json').read_text())['facts']


class _F(dict):
    """F['taxFreeThreshold'] -> the numeric value from content/facts.json, for building calc strings."""
    def __missing__(self, k):
        v = _facts()[k]['value']
        if not isinstance(v, (int, float)):
            raise KeyError(f'fact {k} is not numeric')
        return v


F = _F()


def _slug(s: str) -> str:
    return re.sub(r'[^a-z0-9-]+', '-', s.lower()).strip('-')


def _expand(expr: str) -> str:
    """Replace F["factKey"] with its numeric value from content/facts.json."""
    return re.sub(r'F\[["\'](\w+)["\']\]', lambda m: str(F[m.group(1)]), expr)


def _calc(expr: str) -> float:
    expr = _expand(expr)
    v = eval(expr.replace('^', '**'), {'__builtins__': {}}, {'round': round, 'abs': abs, 'sqrt': math.sqrt, 'log': math.log})
    return round(v, 6)


def _clean(d: dict) -> dict:
    return {k: v for k, v in d.items() if v is not None}


# ---- visuals -------------------------------------------------------------
def v_steps(*lines): return {'type': 'steps', 'lines': list(lines)}
def v_stat(value, label): return {'type': 'stat', 'value': value, 'label': label}
def v_split(*segs, title=None):
    return _clean({'type': 'split', 'title': title, 'segments': [_clean({'label': s[0], 'pct': s[1], 'amount': s[2] if len(s) > 2 else None}) for s in segs]})
def v_compare(*items):
    return {'type': 'compare', 'items': [_clean({'title': i[0], 'icon': i[2] if len(i) > 2 else None, 'points': list(i[1])}) for i in items]}
def v_icon(name, caption=None): return _clean({'type': 'icon', 'name': name, 'caption': caption})
def v_ledger(rows, title=None, total=None):
    r = [_clean({'label': x[0], 'amount': x[1], 'tone': x[2] if len(x) > 2 else None, 'note': x[3] if len(x) > 3 else None}) for x in rows]
    return _clean({'type': 'ledger', 'title': title, 'rows': r, 'total': {'label': total[0], 'amount': total[1]} if total else None})
def v_statement(title, rows): return {'type': 'statement', 'title': title, 'rows': [{'date': a, 'desc': b, 'amount': c} for a, b, c in rows]}
def v_payslip(employer, period, rows, net):
    return {'type': 'payslip', 'employer': employer, 'period': period, 'net': net,
            'rows': [_clean({'label': r[0], 'amount': r[1], 'kind': r[2], 'fact': r[3] if len(r) > 3 else None}) for r in rows]}


# ---- questions -----------------------------------------------------------
class Q(dict):
    pass


def _q(base, qtype, concept, prompt, explanation, difficulty, hint, visual, **extra):
    d = {'id': '', 'concept': concept, 'qtype': qtype, 'prompt': prompt}
    d.update(extra)
    d['hint'] = hint
    d['explanation'] = explanation
    d['difficulty'] = difficulty
    d['visual'] = visual
    return Q(_clean(d))


def mcq(concept, prompt, options, answer, explanation, d=1, hint=None, visual=None):
    """options: list of str or (str, why). answer: index."""
    opts = [({'text': o} if isinstance(o, str) else _clean({'text': o[0], 'why': o[1]})) for o in options]
    return _q(None, 'mcq', concept, prompt, explanation, d, hint, visual, options=opts, answer=answer)


def tf(concept, prompt, answer, explanation, d=1, hint=None, visual=None):
    return _q(None, 'truefalse', concept, prompt, explanation, d, hint, visual, answer=answer)


def num(concept, prompt, calc, explanation, prefix=None, suffix=None, tol=0, d=2, hint=None, visual=None):
    return _q(None, 'numeric', concept, prompt, explanation, d, hint, visual, answer=_calc(calc), tolerance=tol if tol else None, prefix=prefix, suffix=suffix, calc=_expand(calc))


def slider(concept, prompt, lo, hi, step, calc, tol, explanation, prefix=None, suffix=None, d=1, hint=None, visual=None):
    return _q(None, 'slider', concept, prompt, explanation, d, hint, visual, min=lo, max=hi, step=step, answer=_calc(calc), tolerance=tol, prefix=prefix, suffix=suffix, calc=_expand(calc))


def blank(concept, sentence, options, answer, explanation, d=1, hint=None, visual=None, prompt='Fill the gap.'):
    return _q(None, 'blank', concept, prompt, explanation, d, hint, visual, sentence=sentence, options=options, answer=answer)


def match(concept, prompt, pairs, explanation, d=1, hint=None, visual=None):
    return _q(None, 'match', concept, prompt, explanation, d, hint, visual, pairs=[list(p) for p in pairs])


def order(concept, prompt, items, explanation, d=2, hint=None, visual=None):
    return _q(None, 'order', concept, prompt, explanation, d, hint, visual, items=items)


def sort(concept, prompt, buckets, items, explanation, d=1, hint=None, visual=None):
    """items: list of (text, bucket 0|1)."""
    return _q(None, 'sort', concept, prompt, explanation, d, hint, visual, buckets=list(buckets), items=[{'text': t, 'bucket': b} for t, b in items])


def tap(concept, prompt, visual, answer, explanation, d=1, hint=None):
    return _q(None, 'tap', concept, prompt, explanation, d, hint, visual, answer=answer)


# ---- registries ----------------------------------------------------------
def _merge_json(name: str, new: dict):
    p = CONTENT / name
    cur = json.loads(p.read_text())
    changed = False
    for k, v in new.items():
        if cur.get(k) != v:
            cur[k] = v
            changed = True
    if changed:
        p.write_text(json.dumps(cur, indent=2, ensure_ascii=False) + '\n')


def register_terms(terms: dict):
    _merge_json('glossary.json', terms)


def register_concepts(concepts: dict):
    _merge_json('concepts.json', concepts)


# ---- lesson --------------------------------------------------------------
class Lesson:
    def __init__(self, lid, title, objective, sources, minutes=6):
        self.id, self.title, self.objective, self.minutes = lid, title, objective, minutes
        self.unit = int(lid.split('.')[0])
        self.sources = [{'name': n, 'url': u} for n, u in sources]
        self.screens = []
        self.bank = []
        self._n = {}

    def _qid(self, tag):
        n = self._n[tag] = self._n.get(tag, 0) + 1
        return f"u{self.unit}l{self.id.split('.')[1]}-{tag}-{n}" if tag not in ('hook',) else f"u{self.unit}l{self.id.split('.')[1]}-hook"

    def _question(self, step, q, tag):
        q = Q(q)
        q['id'] = self._qid(tag)
        # keep key order stable: id first
        ordered = {'id': q['id']}
        ordered.update({k: v for k, v in q.items() if k != 'id'})
        self.screens.append({'kind': 'question', 'step': step, 'q': ordered})

    def hook(self, q): self._question('hook', q, 'hook')
    def tryit(self, q): self._question('try', q, 'try')
    def guided(self, q): self._question('guided', q, 'g')
    def independent(self, q): self._question('independent', q, 'i')

    def teach(self, step, title, body, visual=None):
        self.screens.append(_clean({'kind': 'teach', 'step': step, 'title': title, 'body': body, 'visual': visual}))

    def core(self, title, body, visual=None): self.teach('core', title, body, visual)
    def example(self, title, body, visual=None): self.teach('example', title, body, visual)

    def apply(self, title, body, action):
        self.screens.append({'kind': 'apply', 'step': 'apply', 'title': title, 'body': body, 'action': action})

    def recap(self, a, b, c):
        self.screens.append({'kind': 'recap', 'step': 'recap', 'bullets': [a, b, c]})

    def review(self, q):
        q = Q(q)
        q['id'] = f"u{self.unit}l{self.id.split('.')[1]}-r-{len(self.bank) + 1}"
        ordered = {'id': q['id']}
        ordered.update({k: v for k, v in q.items() if k != 'id'})
        self.bank.append(ordered)

    def _warn_long(self):
        facts = json.loads((CONTENT / 'facts.json').read_text())['facts']
        def plain(t):
            t = re.sub(r'\{\{(\w+)\}\}', lambda m: facts.get(m.group(1), {}).get('display', ''), t)
            t = re.sub(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]', r'\1', t)
            return t.replace('**', '')
        for i, sc in enumerate(self.screens, 1):
            if sc['kind'] == 'teach':
                extra = ' '.join(sc['visual']['lines']) if sc.get('visual', {}).get('type') == 'steps' else ''
                txt = f"{sc['title']} {sc['body']} {extra}"
            elif sc['kind'] == 'apply':
                txt = f"{sc['title']} {sc['body']} {sc['action']}"
            else:
                continue
            n = len([w for w in plain(txt).split() if re.search(r'[A-Za-z0-9$%]', w)])
            if n > 60:
                print(f'  WARN screen {i} "{sc.get("title")}": {n} words')

    def write(self):
        self._warn_long()
        d = {'id': self.id, 'unit': self.unit, 'title': self.title, 'objective': self.objective, 'minutes': self.minutes,
             'sources': self.sources, 'screens': self.screens, 'reviewBank': self.bank}
        out = CONTENT / f'unit{self.unit}'
        out.mkdir(exist_ok=True)
        (out / f'{self.id}.json').write_text(json.dumps(d, indent=1, ensure_ascii=False) + '\n')
        return out / f'{self.id}.json'


def write_check(unit: int, title: str, questions: list, pass_pct=80):
    qs = []
    for i, q in enumerate(questions, 1):
        q = Q(q)
        ordered = {'id': f'u{unit}c-{i:02d}'}
        ordered.update({k: v for k, v in q.items() if k != 'id'})
        qs.append(ordered)
    d = {'id': f'{unit}.check', 'unit': unit, 'title': title, 'passPct': pass_pct, 'questions': qs}
    out = CONTENT / f'unit{unit}'
    out.mkdir(exist_ok=True)
    (out / 'check.json').write_text(json.dumps(d, indent=1, ensure_ascii=False) + '\n')

"""Render the parts map from pinned git objects. No scientific execution."""
from collections import defaultdict
from pathlib import Path
import argparse
import json
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
URL = 'https://github.com/originaxiom/origin-axiom/'
LISTEN = 'agy/qhc-listening-2026-12'
SM3 = 'sm3/banking'
SM2 = 'sm2/banking'
CHAT = 'chat1/web-seat'


def git(*args, data=None):
    return subprocess.check_output(['git', *args], text=True, cwd=ROOT, input=data)


def require(ok, what):
    if not ok:
        raise ValueError(what)


def render():
    pins = {}
    targets = set()
    for line in (HERE / 'BRANCHES.md').read_text().splitlines():
        if not line.startswith('| ') or URL not in line:
            continue
        b = line.split('|')[1].strip()
        rev, path = line.split(URL+'blob/')[1].split(')')[0].split('/', 1)
        require(b not in pins and re.fullmatch('[a-f0-9]{40}', rev), b)
        pins[b] = rev
        targets.add(rev+':'+path)
    require(len(pins) == 37, 'check the snapshot size')
    arcs = defaultdict(list)
    for name in git('ls-tree', '--name-only', pins['main']+':frontier').splitlines():
        match = re.match(r'(B\d+)(?:_|$)', name)
        if match:
            arcs[match[1]].append('frontier/'+name)
    web = git('ls-tree', '--name-only', pins[CHAT]+':relays').splitlines()
    docs = dict(sm_spec='SM_SPECIFICATION_LEDGER', toe='TOE_REQUIREMENTS_LEDGER',
                argument='THE_ARGUMENT', weave='THE_WEAVE', score='TOTAL_INPUTS_SCOREBOARD',
                plan='THE_PLAN', ready='READY_TO_LOOK', roadmap='THE_ROADMAP_2026-12-01',
                path='THE_PATH', harvest='HARVEST_LEDGER', who='WHO_SAID_IT')
    sources = {k: ('main', 'docs/'+v+'.md') for k, v in docs.items()}
    sources.update({
        'genesis': ('main', 'GENESIS.md'),
        'F1-7': (LISTEN, 'relays/agy_2026-12_qhc_listening/foundational_evidence_gate_ledger.md'),
        'M47': (LISTEN, 'relays/agy_2026-12_qhc_listening/M47_ERRATA_AND_N5_COUNTEREXAMPLES.md'),
        'SM14': ('sm/banking', 'relays/sm_thoughts_2026-12-31/WHO_PULLS_WHOM.md'),
    })
    for key in ('M115', 'M117'):
        sources[key] = (SM2, 'relays/sm2_'+key+('_two' if key == 'M115' else '_six')+'/ANSWER.md')
    for key in ('M129', 'M131', 'M146'):
        sources[key] = (SM3, 'relays/sm3_bank/'+key+'/REPORT.md')

    def ref(key):
        tag = key
        kind = 'blob'
        if key in ('spread', 'rest', 'register', 'M66', 'M68', 'SIX', 'FINITE'):
            path = key+'.md'
            if key.islower():
                path = '../claims/physical_registration/'+path.upper()
            if key.startswith('M'):
                path = '../PHYSICAL_TO_MAIN_2026-12-31_'+path
            require((HERE / path).is_file(), key)
            return f'[{key}]({path})'
        if key in arcs:
            require(len(arcs[key]) == 1, 'ambiguous arc '+key)
            b, path, kind = 'main', arcs[key][0], 'tree'
        elif re.fullmatch(r'A\d+', key):
            matches = [f for f in web if '_'+key+'_' in f]
            require(len(matches) == 1, f'{key}: {matches}')
            b, path = CHAT, 'relays/'+matches[0]
        elif re.fullmatch(r'P\d+', key):
            b, path = 'main', 'docs/POINT_REGISTER.md'
            git('grep', '-q', '-F', '| P-'+key[1:]+' |', pins[b], '--', path)
        elif re.fullmatch(r'Q\d+', key):
            b, path = 'queue', 'queue/cards/'+key+'.json'
            card = json.loads(git('show', pins[b]+':'+path))
            require(card['id'] == key, key)
            tag += ' '+card['status']
        else:
            b, path = sources[key]
        targets.add(pins[b]+':'+path)
        return f'[{tag}]({URL}{kind}/{pins[b]}/{path})'

    rows = [line.split('|') for line in (HERE/'parts.txt').read_text().splitlines()
            if line and not line.startswith('#')]
    count = sum(map(len, arcs.values()))
    lines = ['# What each part supplies', '',
             f'{len(rows)} joins and components. Lookup covered {count} numbered frontier paths at the pinned main. '
             'This is a selected map. A path count is neither a proof count nor a completeness claim.',
             '', 'Arrows here give the order of this reading. They include questions and controls. '
             'They do not license composition of models. The standing is my assessment for this assembly. '
             'Queue states are read from the pinned cards. See [snapshot](BRANCHES.md) and [plan](PLAN.md).','']
    seen = set()
    region = ''
    for key, group, name, state, deps, given, result, owed, refs in rows:
        require(key not in seen and re.fullmatch('[a-z]+', key), key)
        require(state in 'Choice Conditional Open Premise Control Review Constraint'.split(), state)
        require(all([name, given, result, owed, refs, deps]), key)
        parents = [] if deps == '-' else deps.split()
        require(set(parents) <= seen, (key, parents))
        seen.add(key)
        if group != region:
            lines.extend(['## '+group, ''])
            region = group
        links = ', '.join(f'[{p}](#{p})' for p in parents) or 'independent entry'
        lines.extend([f'<a id="{key}"></a>', f'### {name}', '',
                      f'**{state}** · {links}', '', f'- **Assume** — {given}',
                      f'- **Obtain or test** — {result}', f'- **Still owed** — {owed}',
                      '- **Read** — '+' · '.join(map(ref, refs.split())), ''])
    result = git('cat-file', '--batch-check', data='\n'.join(sorted(targets))+'\n').splitlines()
    require(len(result) == len(targets) and all(' missing' not in v for v in result),
            [v for v in result if ' missing' in v])
    print(len(pins), 'pins,', len(targets), 'git paths,', len(rows), 'components,', count, 'numbered paths')
    return '\n'.join(lines), sorted(p for paths in arcs.values() for p in paths)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--list-arcs', action='store_true', help='Print every numbered path including duplicate IDs')
    args = parser.parse_args()
    text, paths = render()
    if args.list_arcs:
        print(*paths, sep='\n')
    elif args.check:
        require((HERE / 'PARTS.md').read_text() == text, 'regenerate PARTS.md')
    else:
        (HERE / 'PARTS.md').write_text(text)

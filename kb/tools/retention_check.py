import glob, os, re
from pathlib import Path
txt = {f.replace(os.sep, '/'): Path(f).read_text(encoding='utf-8') for f in glob.glob('kb/**/*.md', recursive=True)}
txt['kb/01-governance/vocabularies.json'] = Path('kb/01-governance/vocabularies.json').read_text(encoding='utf-8')
def find(p):
    return [f.split('/')[-1] for f, t in txt.items() if re.search(p, t, re.I)]
items = [
 ('D01', '10 purpose questions', r'started but never finished'), ('D01', 'forward/reverse tracing', r'Reverse, from each major business workflow'), ('D01', 'disposition vocabulary', r'MISSING_WORKER'),
 ('D01', '100% disposition, not utilization', r'100% code utilization'), ('D01', 'master table', r'Missing connection / root cause'),
 ('D02', '8 understanding questions', r'(What problem does it solve|the problem it solves)'), ('D02', 'delegation categories', r'parallel, sequential, shared or blocked'), ('D02', 'readiness register', r'whether work can continue without it'),
 ('D02', 'no invented dates', r'(no dates without capacity|no calendar dates on a roadmap unless team capacity)'), ('D02', 'report A-K + first 5-10 tasks', r'first 5.10 tasks'),
 ('D03', 'vibe-coded scope', r'vibe coding'), ('D03', 'exact command when check impossible', r'exact command, access or evidence'), ('D03', '7 remediation groups', r'long-term improvements'),
 ('D04', '4 parameters', r'`constraints`'), ('D04', '8 validation questions', r'partial or complete fix'), ('D04', '15-section report', r'Unverifiable findings and open questions'), ('D04', 'validation statuses', r'ALREADY_FIXED'),
 ('D05', 'Stages A-H', r'H \| Continuous improvement'), ('D05', 'applicability classes', r'MANDATORY, RECOMMENDED, OPTIONAL'), ('D05', 'exception expiry', r'expires_at'), ('D05', 'tech profiles', r'profile may only make rules stricter'),
 ('D06', 'no mocks', r'mocks just to make tests pass'), ('D06', 'progress vs verification separate', r'separately from verification'), ('D06', '15-section discovery report', r'Infrastructure limitations'), ('D06', 'implementation report', r'Commands executed'),
 ('D06', 'AGENTS.md generation', r'AGENTS\.md'), ('D06', 'Supabase block (K060 deferred)', r'SECURITY DEFINER'),
 ('D07', '12 deliverables', r'release-readiness-checklist'), ('D07', 'final quality review', r'Final quality review'), ('D07', 'failed ops no partial data', r'partial or inconsistent data'), ('D07', 'no invented NFR targets', r'never invent one'),
 ('D08', 'compliance matrix', r'compliance matrix'), ('D08', 'cache isolation', r'cache isolation'), ('D08', 'D08 §9 ten items', r'automated security pipeline'),
 ('D09', '20-item priority order', r'inadequate security logging'), ('D09', 'reports 01-10', r'10-retest-report'), ('D09', 'coverage denominators', r'denominator'), ('D09', 'only supported files', r'Only files supported'), ('D09', 'config != active', r'does not mean the configuration is active'),
 ('D10', 'A-J presentation', r'Expected costs'), ('D10', '12 phases as INFO', r'12-phase list'), ('D10', 'greenfield rule', r'Greenfield mode'), ('D10', 'regression test per bug', r'regression test that fails before'),
 ('D11', '8 diagrams', r'security-architecture\.mmd'), ('D11', 'cost scenarios A-E', r'(cost at scale|cost at increased usage or scale)'), ('D11', 'provenance classes', r'INFERRED'), ('D11', 'SDLC flow', r'post-deployment validation'), ('D11', 'env isolation', r'never uses production credentials'),
 ('D12', 'business logic area D', r'Functionality and business logic'), ('D12', 'files reviewed', r'Files reviewed'), ('D12', 'closing principle', r'Understand before changing'), ('D12', 'evidence ladder', r'IMPLEMENTED_IN_CODE'), ('D12', 'do not overwrite user changes', r'overwrite or discard existing user changes'),
 ('D13', 'core principle', r'users should not have to adapt'), ('D13', 'think-beyond (INFO)', r'Think beyond'), ('D13', 'proposal format', r'Proposals'), ('D13', 'component review list', r'multi-record editors'), ('D13', 'WCAG 2.2 AA', r'WCAG 2\.2'),
]
deferred = [('D05', 'local scripts with meaningful exit codes', 'K048'), ('D06', 'concrete CI quality gates', 'K048'), ('D06', 'six monitoring dashboards', 'K047'), ('D10', 'release record and rollback', 'K026'),
            ('D10', 'CI stage placement A-D', 'K048'), ('D10', 'design-system token list', 'K043'), ('D03', 'SonarQube for IDE / database-native testing tools', 'K111'),
            ('D05', '8 template types', 'K051'), ('D05', 'Definition of Done', 'K014 (gap)'), ('D06', 'Supabase profile as a document', 'K060 (deferred, D-14)'),
            ('D06', 'do not assume root access, Docker or agents', 'K047'), ('D06', 'do not automatically fix everything', 'K031'), ('D05/D06/D10', 'measure before optimizing', 'K046')]
ok = 0
for s, name, pat in items:
    f = find(pat)
    print(f"{'OK  ' if f else 'MISS'} | {s} | {name} | {', '.join(f[:3])}")
    ok += bool(f)
print(f"\nretained {ok}/{len(items)}")
print("items homed in W2b/W4 documents (written since W3; K060 still deferred by D-14):")
for s, n, k in deferred:
    print(f"  {s} | {n} -> {k}")

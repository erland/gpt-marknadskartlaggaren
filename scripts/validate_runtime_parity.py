#!/usr/bin/env python3
"""Verify six generated contracts and domain resource parity (not live model tests)."""
import argparse,json
from pathlib import Path
import yaml
from lib.project_model import normalize_capability_contract, normalize_artifact_contract, normalize_workspace_state_contract, normalize_tool_contract
def validate(root):
    cfg=yaml.safe_load((root/'gpt-project.yaml').read_text())
    model=yaml.safe_load((root/'runtime-parity.yaml').read_text())
    targets={
        'chatgpt_chat':('chat','assistant/runtime-contract.json','assistant/instructions.md'),
        'claude_project':('claude','project/runtime-contract.json','project/instructions.md'),
        'claude_skills':('claude-skills','runtime-contract.json','skills/marknadskartlaggaren/SKILL.md'),
        'claude_plugin':('claude-plugin','runtime-contract.json','skills/marknadskartlaggaren/SKILL.md'),
        'opencode':('opencode','.opencode/runtime-contract.json','AGENTS.md'),
        'openai_plugin':('plugin','runtime-contract.json','skills/marknadskartlaggaren/SKILL.md')}
    errors=[]
    def check(ok,msg):
        if not ok: errors.append(msg)
    canonical=(root/cfg['instructions']['canonical']).read_text().strip()
    check(set(model['registered_runtimes'])==set(targets)==set(cfg['runtime_parity']['registered_runtimes']),'runtime registry drift')
    check(not cfg['runtime']['custom_gpt']['enabled'],'retired Custom GPT enabled')
    check(not cfg['engine']['enabled'],'unexpected project engine')
    for rid,(folder,contract,instr) in targets.items():
        d=root/'build'/folder
        payload=json.loads((d/contract).read_text())
        check(payload['runtime_id']==rid,f'{rid}: incorrect runtime id')
        check(model['runtimes'][rid]['active'] and model['runtimes'][rid]['host_acceptance']=='unverified',f'{rid}: host status drift')
        for category,normalizer in [('capabilities',normalize_capability_contract),('artifacts',normalize_artifact_contract),('workspace_state',normalize_workspace_state_contract),('tools',normalize_tool_contract)]:
            check(payload[category]==normalizer(cfg),f'{rid}: {category} drift')
        check(canonical in (d/instr).read_text(),f'{rid}: canonical instruction changed')
        for s in ['research-state.yaml','runtime/templates/market-map-report.md','knowledge/KNOWLEDGE.md',*[str(x.relative_to(root)) for x in (root/'src/policies').glob('*.md')]]:
            source=root/s
            names={source.name,'market-knowledge.md'} if source.name=='KNOWLEDGE.md' else {source.name}
            check(any(f.read_bytes()==source.read_bytes() for f in d.rglob('*') if f.is_file() and f.name in names),f'{rid}: resource absent or changed {s}')
        check(not any(d.rglob('*.py')),f'{rid}: development scripts leaked')
    return errors
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--project-root',default='.'); a=ap.parse_args()
    errors=validate(Path(a.project_root).resolve())
    print('Runtime parity (structural): '+('FAIL' if errors else 'PASS'))
    for err in errors: print(err)
    raise SystemExit(bool(errors))

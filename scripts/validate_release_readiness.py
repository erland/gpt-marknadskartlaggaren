#!/usr/bin/env python3
"""Gate locally verifiable delivery; host acceptance cannot be asserted here."""
import argparse,subprocess,sys
from pathlib import Path
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--project-root',default='.'); a=p.parse_args()
    root=Path(a.project_root).resolve()
    for script,extra in [('validate_distributions.py',[]),('validate_generated_delivery.py',['--require-current-targets']),('validate_runtime_parity.py',[])]:
        subprocess.run([sys.executable,str(root/'scripts'/script),'--project-root',str(root),*extra],check=True)
    print('Structural delivery gate: PASS; live host acceptance remains unverified')

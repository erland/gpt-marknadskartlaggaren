#!/usr/bin/env python3
"""Prevent CI/release validation step drift."""
import argparse
from pathlib import Path
import yaml
def steps(path):
    doc=yaml.safe_load(path.read_text())
    job=next(iter(doc['jobs'].values()))
    return [s['run'] for s in job['steps'] if 'run' in s and not s.get('id') and 'gh release upload' not in s['run']]
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--project-root',default='.'); a=p.parse_args()
    root=Path(a.project_root)
    ci=steps(root/'.github/workflows/ci.yml')
    release=steps(root/'.github/workflows/release.yml')
    ci=[x.replace('0.0.0-ci','VERSION') for x in ci]
    release=[x.replace('${{ steps.version.outputs.version }}','VERSION') for x in release]
    assert ci==release, 'CI/release gates differ'
    print('Workflow parity: PASS')

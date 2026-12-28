# Marknadskartläggaren

Aktuell, källbaserad marknadskartläggning av kommersiella och open source-produkter. Slutleveransen är en nedladdningsbar Markdown-rapport.

## Version och distributioner

Projektversion 1.3.0; kanonisk distributionsmotor GPT Byggaren 1.7.1, installerad oförändrad i källprojektet. Sex peer-distributioner: Chat ZIP, OpenAI Plugin, Claude Projects, Claude Skills, Claude Plugin och OpenCode. Custom GPT är ett historiskt, inaktivt mål. Ingen separat projektspecifik Engine behövs: alla Python-skript är utvecklingsverktyg, inte assistentens runtimeverktyg.

Full funktion kräver aktuell webbresearch, skrivbar arbetsyta, filskapande och persistent state. Utan persistent state används konversationsjournalen; utan filskapande kan slutleveransen inte fullföljas. Paketeringskontroller är inte funktionella värdmiljötester.

## Bygg och verifiera

Kör från en ren projektrot med Python 3.12 och PyYAML/jsonschema:

```bash
export PYTHONDONTWRITEBYTECODE=1
python scripts/lint_gpt_project.py --project-root .
python scripts/project_hygiene.py --project-root . --mode checkpoint
python -m unittest discover -s tests -p 'test_*.py'
python scripts/validate_instruction_adherence.py --project-root .
python scripts/validate_model_robustness.py --project-root .
python scripts/build_distributions.py --project-root . --version 1.3.0
python scripts/validate_distributions.py --project-root .
python scripts/validate_release_readiness.py --project-root .
python scripts/validate_workflow_parity.py --project-root .
python scripts/verify_reproducible_build.py
```

Releaseworkflow använder GitHub-release-taggen som versionskälla. Se STATUS.md, project-status.yaml och docs/migration-1.7.1.md. Historiska Custom GPT-mallar och äldre hjälpskript behålls för spårbarhet men ingår inte i aktiva gates.

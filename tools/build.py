#!/usr/bin/env python3
"""Build registered figures and HTML; add PDF/preview export with --full."""
import argparse
import importlib
import os
from pathlib import Path
import shutil
import subprocess
import sys

from check_artifacts import ArtifactRegistry, ROOT
from native_svg import check_native_renderer


class BuildError(RuntimeError):
    pass


def check_dependencies(full=False, groups=None):
    """Check the current Tide renderers before starting any output writes."""
    font_root = Path(os.environ.get('VAULT_FONT_ROOT', '/usr/share/fonts'))
    if groups is not None and set(groups) <= {'presentation-build'}:
        return  # This generator uses only the Python standard library.
    if groups is not None and 'backbone-atlas' in groups:
        missing = []
        try:
            check_native_renderer()
        except (OSError, RuntimeError, subprocess.SubprocessError) as exc:
            missing.append(str(exc))
        fonts = (font_root / 'opentype/noto/NotoSansCJK-Regular.ttc',
                 font_root / 'google-droid-fonts/DroidSansFallback.ttf')
        if not any(Path(font).is_file() for font in fonts):
            missing.append('Noto Sans CJK or Droid Sans Fallback')
        if missing:
            raise BuildError('Backbone atlas dependencies missing: ' + ', '.join(missing) +
                             '; install python3 librsvg2-2 libcairo2 fonts-noto-cjk')
        if set(groups) <= {'presentation-build', 'backbone-atlas'}:
            return  # Native SVG rendering; no Python image packages or browser.
    missing = []
    for module, package in [('PIL', 'Pillow'), ('cairosvg', 'CairoSVG / Cairo')]:
        try:
            importlib.import_module(module)
        except (ImportError, OSError) as exc:
            missing.append(f'{package}: {exc}')
    fonts = [
        font_root / 'opentype/noto/NotoSansCJK-Regular.ttc',
        font_root / 'opentype/noto/NotoSansCJK-Bold.ttc',
        font_root / 'truetype/dejavu/DejaVuSans.ttf',
        font_root / 'truetype/dejavu/DejaVuMathTeXGyre.ttf',
    ]
    if full:
        fonts.append(font_root / 'opentype/noto/NotoSansCJK-Medium.ttc')
        executable = os.environ.get('VAULT_CHROMIUM')
        if executable:
            if not (Path(executable).is_file() and os.access(executable, os.X_OK)):
                missing.append('VAULT_CHROMIUM must name an executable Chromium binary')
            if not shutil.which('node') or subprocess.run(
                    ['node', '-e', 'require("playwright-core")'], cwd=ROOT,
                    capture_output=True).returncode:
                missing.append('VAULT_CHROMIUM requires Node.js and playwright-core')
        elif not shutil.which('playwright-cli'):
            missing.append('playwright-cli is not on PATH')
        if not executable and not (shutil.which('google-chrome') or shutil.which('google-chrome-stable')
                or Path('/opt/google/chrome/chrome').is_file()):
            missing.append('Google Chrome is not installed')
    missing.extend(f'missing font: {font}' for font in fonts if not Path(font).is_file())
    if missing:
        instructions = [
            'Build dependencies are missing:', *[f'  - {item}' for item in missing],
            'Install Python dependencies in your active Python environment:',
            '  python3 -m pip install -r 20-tide-decentralized-neural-network/figures/requirements.txt',
            'On Debian/Ubuntu install Cairo and fonts:',
            '  sudo apt-get install libcairo2 fonts-noto-cjk fonts-dejavu-core fonts-dejavu-extra',
        ]
        if full:
            instructions += [
                'For full export also install Google Chrome, Node.js 18+ and:',
                '  sudo apt-get install fonts-noto-cjk-extra',
                '  npm install --global @playwright/cli@0.1.12',
            ]
        raise BuildError('\n'.join(instructions))


def run_build(registry, *, full=False, groups=None):
    plan = registry.build_plan(full, groups)
    for index, group in enumerate(plan, 1):
        print(f'[{index}/{len(plan)}] {group["name"]}', flush=True)
        # Use the caller's Python/virtual environment, with repository-relative
        # commands executed from the repository root even when invoked elsewhere.
        command = [sys.executable, *group['command'][1:]]
        before = registry.fingerprint(group['name'])
        registry.invalidate(group['name'])
        result = subprocess.run(command, cwd=registry.root)
        if result.returncode:
            raise BuildError(f'{group["name"]} failed (exit {result.returncode}); build stopped')
        missing = [path for path in group['outputs'] if not (registry.root / path).is_file()]
        if missing:
            raise BuildError(f'{group["name"]} did not produce: '+', '.join(missing))
        registry.record_build(group['name'], before)
    errors, _ = registry.audit(require_built=True, groups=[group['name'] for group in plan])
    if errors:
        raise BuildError('\n'.join(errors))
    return plan


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full', action='store_true', help='Also export PDF, preview and browser report.')
    parser.add_argument('--group', action='append', help='Build only this group and its dependencies (repeatable).')
    args = parser.parse_args()
    try:
        registry = ArtifactRegistry()
        errors, _ = registry.audit()
        if errors:
            raise BuildError('\n'.join(errors))
        if args.full and args.group:
            raise BuildError('choose --full or --group, not both')
        selected = registry.build_plan(args.full, args.group)
        check_dependencies(any(g.get('build_mode') == 'full' for g in selected),
                           groups=[g['name'] for g in selected])
        plan = run_build(registry, full=args.full, groups=args.group)
        subprocess.run([sys.executable, str(ROOT / 'tools/check_links.py')], cwd=ROOT, check=True)
        checker = ROOT / '20-tide-decentralized-neural-network/tools/check_documents.py'
        command = [sys.executable, str(checker)]
        if args.full:
            command.append('--require-built')
        subprocess.run(command, cwd=ROOT, check=True)
    except (BuildError, ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as exc:
        print(f'BUILD FAILED: {exc}', file=sys.stderr)
        return 1
    print(f'Built and checked {len(plan)} groups / {sum(len(g["outputs"]) for g in plan)} outputs')
    for name, (status, reason) in registry.states().items():
        if name not in {g['name'] for g in plan} and status != 'CURRENT':
            print(f'{status}: {name}: {reason}; build with --group {name} when needed')
    return 0


if __name__ == '__main__':
    sys.exit(main())

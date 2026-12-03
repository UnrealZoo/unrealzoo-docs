#!/usr/bin/env python3
"""Static, dependency-free checks against explicit upstream source checkouts.

This does not start UE or assert server capabilities. Parser checks execute only
upstream argparse construction, never a demo's imports or top-level listeners.
"""
import argparse
import ast
import inspect
import json
from pathlib import Path
import re


def methods(path, class_name):
    tree = ast.parse(path.read_text())
    cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == class_name)
    return {n.name: n for n in cls.body if isinstance(n, ast.FunctionDef)}


def signature(node):
    args = node.args
    positional = args.posonlyargs + args.args
    default_start = len(positional) - len(args.defaults)
    params = []
    for i, arg in enumerate(positional):
        if arg.arg == 'self':
            continue
        params.append(inspect.Parameter(arg.arg, inspect.Parameter.POSITIONAL_OR_KEYWORD,
                      default=None if i >= default_start else inspect.Parameter.empty))
    for arg, default in zip(args.kwonlyargs, args.kw_defaults):
        params.append(inspect.Parameter(arg.arg, inspect.Parameter.KEYWORD_ONLY,
                      default=None if default is not None else inspect.Parameter.empty))
    if args.kwarg:
        params.append(inspect.Parameter(args.kwarg.arg, inspect.Parameter.VAR_KEYWORD))
    return inspect.Signature(params)


def python_blocks(text):
    # Strip Markdown blockquote prefixes before finding fenced code.
    text = re.sub(r'^> ?', '', text, flags=re.M)
    return re.findall(r'^```python\n(.*?)^```', text, re.M | re.S)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--gym', type=Path, required=True)
    parser.add_argument('--unrealcv', type=Path, required=True)
    parser.add_argument('--docs', type=Path, default=Path(__file__).resolve().parents[1] / 'docs')
    args = parser.parse_args()
    base = methods(args.unrealcv / 'client/python/unrealcv/api.py', 'UnrealCv_API')
    plus = {**base, **methods(args.unrealcv / 'client/python/unrealcv/plus_api.py', 'UnrealCvPlusAPI')}
    launcher = methods(args.unrealcv / 'client/python/unrealcv/launcher.py', 'RunUnreal')
    results = {'python_blocks': 0, 'api_calls_bound': 0, 'script_parsers': [], 'errors': []}
    script_paths = set()
    for lang in ('en', 'zh'):
        for page in sorted((args.docs / lang).glob('*.md')):
            # These pages are being maintained by the main documentation task;
            # historical execution paths in getting-started are intentionally retained.
            if page.stem in ('index', 'getting-started', 'scene-gallery'):
                continue
            text = page.read_text()
            script_paths.update(re.findall(r'python (example/[^\s\\]+\.py)', text))
            for block in python_blocks(text):
                results['python_blocks'] += 1
                try:
                    tree = ast.parse(block)
                    for call in ast.walk(tree):
                        if not isinstance(call, ast.Call):
                            continue
                        fn = call.func
                        method = None
                        if isinstance(fn, ast.Name) and fn.id in ('UnrealCv_API', 'UnrealCvPlusAPI'):
                            method = base['__init__']
                        elif isinstance(fn, ast.Attribute) and isinstance(fn.value, ast.Name):
                            surface = {'api': plus, 'unrealcv': base, 'ue_binary': launcher}.get(fn.value.id)
                            if surface is not None:
                                method = surface.get(fn.attr)
                                if method is None:
                                    raise ValueError(f'Unknown method {fn.value.id}.{fn.attr}')
                        if method is not None:
                            if any(k.arg is None for k in call.keywords):
                                raise ValueError('Dynamic **kwargs require manual review')
                            signature(method).bind(*([None] * len(call.args)),
                                                   **{k.arg: None for k in call.keywords if k.arg is not None})
                            results['api_calls_bound'] += 1
                except (SyntaxError, TypeError, ValueError) as exc:
                    results['errors'].append(f'{page}: {exc}')
    for path in sorted(script_paths):
        source = args.gym / path
        if not source.is_file():
            results['errors'].append(f'Missing script: {path}')
            continue
        tree = ast.parse(source.read_text())
        # Only execute parser.add_argument calls, in source order; all current
        # documented scripts use literal/builtin defaults and types.
        calls = sorted((n for n in ast.walk(tree) if isinstance(n, ast.Call)
                        and isinstance(n.func, ast.Attribute)
                        and isinstance(n.func.value, ast.Name)
                        and n.func.value.id == 'parser' and n.func.attr == 'add_argument'),
                       key=lambda n: n.lineno)
        isolated_parser = argparse.ArgumentParser()
        namespace = {'parser': isolated_parser}
        try:
            for call in calls:
                exec(compile(ast.fix_missing_locations(ast.Module(body=[ast.Expr(value=call)], type_ignores=[])),
                             str(source), 'exec'), namespace)
            parsed = isolated_parser.parse_args(['-e', 'UnrealTrack-Map_ChemicalPlant_1-ContinuousColor-v0'])
            assert parsed.env_id == 'UnrealTrack-Map_ChemicalPlant_1-ContinuousColor-v0'
            results['script_parsers'].append({'path': path, 'env_flags': ['-e', '--env_id'],
                                             'help_lines': len(isolated_parser.format_help().splitlines())})
        except Exception as exc:
            results['errors'].append(f'{path}: isolated parser failed: {exc}')
    # Exercise the genuine upstream command-building method bodies without
    # importing optional graphics/ML packages or creating a server connection.
    selected = ('mount_pak', 'capture_panoramic', 'start_simple_recording', 'annotate_world',
                '_normalize_record_options')
    cls = ast.ClassDef(name='CommandBuilders', bases=[], keywords=[],
                      body=[plus[n] for n in selected], decorator_list=[])
    namespace = {}
    exec(compile(ast.fix_missing_locations(ast.Module(body=[cls], type_ignores=[])), '<upstream builders>', 'exec'), namespace)
    obj = namespace['CommandBuilders']()
    expected = [
        (obj.mount_pak('Extra.pak', return_cmd=True), 'vset /pak/mount Extra.pak 0'),
        (obj.capture_panoramic(0, 'pano.png', width=4096, height=2048, return_cmd=True),
         'vget /camera/0/panoramic pano.png 4096 2048'),
        (obj.start_simple_recording(0, 'clip', 30, 5.0, 'lit,mask', return_cmd=True),
         'vset /captureactor/0/record clip 30 5.0 lit,mask'),
        (obj.annotate_world(return_cmd=True), 'vset /annotation/world'),
    ]
    for actual, wanted in expected:
        if actual != wanted:
            results['errors'].append(f'Command builder mismatch: {actual!r} != {wanted!r}')
    results['command_builders'] = [actual for actual, _ in expected]
    print(json.dumps(results, ensure_ascii=False, indent=2))
    return bool(results['errors'])


if __name__ == '__main__':
    raise SystemExit(main())

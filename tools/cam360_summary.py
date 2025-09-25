#!/usr/bin/env python3
"""
Quick summary/export tool for CAM360 JSON scan results.

Usage:
  python cam360_summary.py --source <folder> --csv out.csv --summary out.json

If you already generated `cam360_data.html`, this script can also scan the
same source folder and write a CSV and a small JSON summary (columns, sample rows).
"""
from __future__ import annotations

import argparse
import csv
import json
import os
from typing import Any, Dict, Iterable, List, Tuple

# Reuse same COLUMN_MAP as main script for consistent display names
COLUMN_MAP: Dict[str, str] = {
    'description': 'Description',
    'vendor': 'Vendor',
    'product-id': 'Product id',
    'product-link': 'Product link',
    'expressions.tool_diameter': 'Diameter',
    'expressions.tool_shaftDiameter': 'Shaft diameter',
    'expressions.tool_overallLength': 'Overall length',
    'geometry.assemblyGaugeLength': 'Length below holder',
    'expressions.tool_shoulderLength': 'Shoulder length',
    'expressions.tool_fluteLength': 'Flute length',
    'expressions.tool_tipLength': 'Tip length',
    'expressions.tool_cornerRadius': 'Corner radius',
    'type': 'Type',
    'unit': 'Unit',
    'geometry.HAND': 'Clockwise spindle rotation',
    'expressions.tool_numberOfFlutes': 'Number of flutes',
    'BMC': 'Material',
    'geometry.assemblyGaugeLength': 'Assembly gauge length',
    'preset.v_f': 'Cutting feedrate',
    'preset.f_z': 'Feed per tooth',
    'preset.v_f_leadIn': 'Lead-in feedrate',
    'preset.v_f_leadOut': 'Lead-out feedrate',
    'preset.v_f_transition': 'Transition feedrate',
    'preset.v_f_ramp': 'Ramp feedrate',
    'preset.ramp_angle': 'Ramp angle',
    'preset.tool_coolant': 'Coolant',
    'preset.use_stepdown': 'Use stepdown',
    'preset.stepdown': 'Stepdown',
    'preset.use_stepover': 'Use stepover',
    'preset.stepover': 'Stepover',
    'preset.n': 'Spindle speed',
    'preset.v_c': 'Surface speed',
    'preset.n_ramp': 'Ramp spindle speed',
    'preset.v_f_plunge': 'Plunge feedrate',
    'preset.f_n': 'Plunge feed per revolution',
}

# Additional English mappings for remaining fields
EXTRA_MAP: Dict[str, str] = {
    '__file': 'File',
    '__file_version': 'File version',
    '__index': 'Index',
    'expressions.tool_assemblyGaugeLength': 'Assembly gauge length',
    'expressions.tool_bodyLength': 'Body length',
    'expressions.tool_description': 'Description',
    'expressions.tool_inclusiveAngle': 'Inclusive angle',
    'expressions.tool_material': 'Material',
    'expressions.tool_number': 'Number',
    'expressions.tool_productId': 'Product id',
    'expressions.tool_productLink': 'Product link',
    'expressions.tool_taperAngle': 'Taper angle',
    'expressions.tool_taperedType': 'Tapered type',
    'expressions.tool_tipDiameter': 'Tip diameter',
    'expressions.tool_vendor': 'Vendor',
    'geometry.CSP': 'CSP',
    'geometry.DC': 'Diameter',
    'geometry.DCX': 'DCX',
    'geometry.LB': 'Length below holder',
    'geometry.LCF': 'Flute length',
    'geometry.NOF': 'Number of flutes',
    'geometry.OAL': 'Overall length',
    'geometry.RE': 'Corner radius',
    'geometry.SFDM': 'Shaft diameter',
    'geometry.TA': 'Taper angle',
    'geometry.shoulder-diameter': 'Shoulder diameter',
    'geometry.shoulder-length': 'Shoulder length',
    'geometry.tip-diameter': 'Tip diameter',
    'geometry.tip-length': 'Tip length',
    'geometry.upper-radius': 'Upper radius',
    'guid': 'GUID',
    'last_modified': 'Last modified',
    'preset.filter_by_hardness': 'Filter by hardness',
    'preset.filter_by_search': 'Filter by search',
    'preset.filter_by_type': 'Filter by type',
    'preset.max_hardness': 'Maximum hardness',
    'preset.min_hardness': 'Minimum hardness',
    'reference_guid': 'Reference GUID',
    'tapered-type': 'Tapered type',
}

COLUMN_MAP.update(EXTRA_MAP)

def extract_preset_info(item: Dict[str, Any]) -> Dict[str, Any]:
    out: Dict[str, Any] = {}
    sv = item.get('start-values', {})
    presets = sv.get('presets') if isinstance(sv, dict) else None
    if presets and isinstance(presets, list) and len(presets) > 0:
        p = presets[0]
        out['preset.v_f'] = p.get('v_f')
        out['preset.f_z'] = p.get('f_z')
        out['preset.v_f_leadIn'] = p.get('v_f_leadIn')
        out['preset.v_f_leadOut'] = p.get('v_f_leadOut')
        out['preset.v_f_transition'] = p.get('v_f_transition')
        out['preset.v_f_ramp'] = p.get('v_f_ramp')
        out['preset.ramp_angle'] = p.get('ramp-angle') or p.get('ramp_angle')
        exprs = p.get('expressions', {}) if isinstance(p, dict) else {}
        out['preset.tool_coolant'] = exprs.get('tool_coolant') or p.get('tool-coolant')
        out['preset.use_stepdown'] = p.get('use-stepdown') or p.get('use_stepdown')
        out['preset.stepdown'] = p.get('stepdown')
        out['preset.use_stepover'] = p.get('use-stepover') or p.get('use_stepover')
        out['preset.stepover'] = p.get('stepover')
        out['preset.n'] = p.get('n')
        out['preset.v_c'] = p.get('v_c')
        out['preset.n_ramp'] = p.get('n_ramp')
        out['preset.v_f_plunge'] = p.get('v_f_plunge')
        out['preset.f_n'] = p.get('f_n')
    return out

def find_json_files(root: str) -> Iterable[str]:
    for dirpath, _, filenames in os.walk(root):
        for name in filenames:
            if name.lower().endswith('.json'):
                yield os.path.join(dirpath, name)

def is_primitive(value: Any) -> bool:
    return isinstance(value, (str, int, float, bool)) or value is None

def flatten_json(obj: Any, parent: str = '') -> Dict[str, Any]:
    out: Dict[str, Any] = {}
    if is_primitive(obj):
        out[parent.rstrip('.') if parent else 'value'] = obj
        return out
    if isinstance(obj, dict):
        for k, v in obj.items():
            path = f"{parent}{k}" if parent else k
            out.update(flatten_json(v, parent=path + '.'))
        return out
    if isinstance(obj, list):
        if all(is_primitive(v) for v in obj):
            joined = '; '.join('' if v is None else str(v) for v in obj)
            out[parent.rstrip('.') if parent else 'value'] = joined
        else:
            out[parent.rstrip('.') if parent else 'value'] = json.dumps(obj, ensure_ascii=False)
        return out
    out[parent.rstrip('.') if parent else 'value'] = json.dumps(obj, ensure_ascii=False)
    return out

def collect_rows(file_paths: Iterable[str]) -> Tuple[List[str], List[Dict[str, Any]]]:
    headers = set()
    rows: List[Dict[str, Any]] = []
    for path in file_paths:
        try:
            with open(path, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except Exception as e:
            rows.append({'__file': path, '__error': f'load_error: {e}'})
            headers.update(['__file', '__error'])
            continue
        if isinstance(data, dict) and isinstance(data.get('data'), list):
            file_version = data.get('version')
            for idx, item in enumerate(data['data']):
                flat = flatten_json(item)
                flat['__file'] = path
                flat['__index'] = idx
                if file_version is not None:
                    flat['__file_version'] = file_version
                headers.update(flat.keys())
                rows.append(flat)
        elif isinstance(data, list):
            for idx, item in enumerate(data):
                flat = flatten_json(item)
                flat['__file'] = path
                flat['__index'] = idx
                headers.update(flat.keys())
                rows.append(flat)
        else:
            flat = flatten_json(data)
            flat['__file'] = path
            headers.update(flat.keys())
            rows.append(flat)
    headers = sorted([h for h in headers if h != '__file'])
    headers = ['__file'] + headers
    return headers, rows

def write_csv(headers: List[str], rows: List[Dict[str, Any]], path: str) -> None:
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(headers)
        for r in rows:
            w.writerow([r.get(h, '') for h in headers])

def write_summary(headers: List[str], rows: List[Dict[str, Any]], path: str, sample: int = 5) -> None:
    summary = {
        'num_files': len(rows),
        'columns': headers,
        'sample_rows': []
    }
    for r in rows[:sample]:
        summary['sample_rows'].append({h: r.get(h, '') for h in headers})
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument('--source', '-s', required=False, default=r'C:\Users\User1\AppData\Roaming\Autodesk\CAM360\libraries\Local')
    p.add_argument('--csv', required=False, help='CSV output path')
    p.add_argument('--summary', required=False, help='JSON summary output path')
    args = p.parse_args()

    if not os.path.isdir(args.source):
        print(f'Source not found: {args.source}')
        return

    files = list(find_json_files(args.source))
    headers, rows = collect_rows(files)

    if args.csv:
        write_csv(headers, rows, args.csv)
        print(f'Wrote CSV to {args.csv}')
    if args.summary:
        write_summary(headers, rows, args.summary)
        print(f'Wrote summary to {args.summary}')
    if not args.csv and not args.summary:
        print('No output requested. Use --csv and/or --summary.')

if __name__ == '__main__':
    main()

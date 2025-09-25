#!/usr/bin/env python3
"""
Scan a folder recursively for .json files (CAM360 libraries) and produce a single
HTML file containing all data in a table.

Usage:
  python cam360_to_html.py --source "C:\\Users\\User1\\AppData\\Roaming\\Autodesk\\CAM360\\libraries\\Local" --output cam360_data.html

The script flattens JSON objects into dot-notated column names. Non-primitive
values (nested objects or arrays) are serialized as compact JSON strings.
"""
from __future__ import annotations

import argparse
import csv
import html
import json
import os
from typing import Any, Dict, Iterable, List, Tuple


# Map flattened keys to user-friendly column names (from the provided screenshot)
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
    'product-id': 'Product id',
    # Preset / feed fields (we will populate these from start-values.presets[0])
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
    'start-values.presets': 'Start presets',
    # Post-process
    'post-process.number': 'Number',
    'post-process.length-offset': 'Length offset',
    'post-process.diameter-offset': 'Diameter offset',
    'post-process.turret': 'Turret',
    'post-process.comment': 'Comment',
    'post-process.manual-tool-change': 'Manual tool change',
    'post-process.live': 'Live tool',
    'post-process.break-control': 'Break control',
}

# Additional automatic English mappings for previously unmapped keys
EXTRA_MAP = {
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

# merge into COLUMN_MAP so render uses them
COLUMN_MAP.update(EXTRA_MAP)


def extract_preset_info(item: Dict[str, Any]) -> Dict[str, Any]:
    out: Dict[str, Any] = {}
    sv = item.get('start-values', {})
    presets = sv.get('presets') if isinstance(sv, dict) else None
    if presets and isinstance(presets, list) and len(presets) > 0:
        p = presets[0]
        # numeric and string fields we want
        out['preset.v_f'] = p.get('v_f')
        out['preset.f_z'] = p.get('f_z')
        out['preset.v_f_leadIn'] = p.get('v_f_leadIn')
        out['preset.v_f_leadOut'] = p.get('v_f_leadOut')
        out['preset.v_f_transition'] = p.get('v_f_transition')
        out['preset.v_f_ramp'] = p.get('v_f_ramp')
        out['preset.ramp_angle'] = p.get('ramp-angle') or p.get('ramp_angle')
        # coolant may be under expressions or tool-coolant
        exprs = p.get('expressions', {}) if isinstance(p, dict) else {}
        out['preset.tool_coolant'] = exprs.get('tool_coolant') or p.get('tool-coolant') or exprs.get('tool_coolant')
        out['preset.use_stepdown'] = p.get('use-stepdown') or p.get('use_stepdown')
        out['preset.stepdown'] = p.get('stepdown')
        out['preset.use_stepover'] = p.get('use-stepover') or p.get('use_stepover')
        out['preset.stepover'] = p.get('stepover')
        out['preset.n'] = p.get('n')
        out['preset.v_c'] = p.get('v_c')
        out['preset.n_ramp'] = p.get('n_ramp')
        out['preset.v_f_plunge'] = p.get('v_f_plunge')
        out['preset.f_n'] = p.get('f_n')
        # material filters
        mat = p.get('material') if isinstance(p.get('material'), dict) else {}
        out['preset.filter_by_type'] = mat.get('category')
        out['preset.filter_by_search'] = mat.get('query')
        out['preset.filter_by_hardness'] = mat.get('use-hardness')
        out['preset.min_hardness'] = mat.get('min-hardness')
        out['preset.max_hardness'] = mat.get('max-hardness')
    return out

def find_json_files(root: str) -> Iterable[str]:
    for dirpath, _, filenames in os.walk(root):
        for name in filenames:
            if name.lower().endswith('.json'):
                yield os.path.join(dirpath, name)


def is_primitive(value: Any) -> bool:
    return isinstance(value, (str, int, float, bool)) or value is None


def flatten_json(obj: Any, parent: str = '') -> Dict[str, Any]:
    """Return a flat mapping of dot-path -> value for JSON object leaves.

    Arrays and nested objects are serialized as JSON strings unless they
    contain purely primitive values (then joined with '; ').
    """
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
        # If list contains only primitives, join them. Otherwise, serialize.
        if all(is_primitive(v) for v in obj):
            joined = '; '.join('' if v is None else str(v) for v in obj)
            out[parent.rstrip('.') if parent else 'value'] = joined
        else:
            out[parent.rstrip('.') if parent else 'value'] = json.dumps(obj, ensure_ascii=False)
        return out

    # Fallback: serialize unknown types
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
            # If a file can't be parsed, record the error and continue
            rows.append({'__file': path, '__error': f'load_error: {e}'})
            headers.update(['__file', '__error'])
            continue

        # If the file contains a top-level 'data' array (CAM360 exports),
        # create one row per item in that array. Otherwise, flatten the
        # top-level JSON object as a single row.
        if isinstance(data, dict) and isinstance(data.get('data'), list):
            file_version = data.get('version')
            for idx, item in enumerate(data['data']):
                flat = flatten_json(item)
                # extract preset values into flat keys
                flat.update(extract_preset_info(item))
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

    # Ensure headers contain __file as first column
    headers = sorted([h for h in headers if h != '__file'])
    headers = ['__file'] + headers
    return headers, rows


def render_html(headers: List[str], rows: List[Dict[str, Any]], title: str = 'CAM360 JSON Data') -> str:
    def td(value: Any) -> str:
        if value is None:
            return '<td></td>'
        s = str(value)
        # Escape and preserve whitespace for long JSON strings
        esc = html.escape(s)
        if '\n' in s or len(s) > 120 or s.strip().startswith('{') or s.strip().startswith('['):
            return f'<td><pre>{esc}</pre></td>'
        return f'<td>{esc}</td>'

    rows_html = []
    # We'll use guid if available, else fallback to __file + __index as row id
    for r in rows:
        row_id = r.get('guid') or f"{r.get('__file','')}-{r.get('__index','') }"
        # Image cell placeholder (button + preview)
        img_cell = f'''<td class="img-cell" data-rowid="{html.escape(str(row_id))}">
            <div class="img-preview" id="img-preview-{html.escape(str(row_id))}"></div>
            <div><input type="file" accept="image/png,image/jpeg" data-rowid="{html.escape(str(row_id))}" class="img-input" style="display:none;"/></div>
            <button class="img-button" data-rowid="{html.escape(str(row_id))}">Choose image</button>
        </td>'''

        # other cells
        other_cells = ''.join(td(r.get(h, '')) for h in headers)
        rows_html.append(f'<tr data-rowid="{html.escape(str(row_id))}">' + img_cell + other_cells + '</tr>')

    # Display names for headers using COLUMN_MAP when available
    display_headers = [COLUMN_MAP.get(h, h) for h in headers]
    header_cells = ''.join(f'<th>{html.escape(h)}</th>' for h in display_headers)

    html_doc = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{html.escape(title)}</title>
  <style>
    body {{ font-family: system-ui, -apple-system, "Segoe UI", Roboto, Arial; padding:16px; }}
    table {{ border-collapse: collapse; width: 100%; table-layout: auto; }}
    th, td {{ border: 1px solid #ddd; padding: 8px; vertical-align: top; text-align: left; }}
    th {{ background: #f3f4f6; position: sticky; top: 0; z-index: 2; }}
        /* Make each table row 20px high */
        tbody tr {{ height: 20px; }}
        tbody tr td, tbody tr th {{ max-height: 20px; overflow: hidden; white-space: nowrap; }}
        pre {{ white-space: pre-wrap; word-break: break-word; margin:0; font-family: Consolas, "Courier New", monospace; font-size: 12px; }}
        tr:nth-child(even) {{ background: #fbfbfb; }}
  </style>
</head>
<body>
  <h1>{html.escape(title)}</h1>
    <p>Files scanned: 0</p>
  <div style="overflow:auto; max-height:80vh;">
        <table>
                        <thead><tr><th>Image</th>{header_cells}</tr></thead>
            <tbody>
                <!-- Empty by default; client will populate after user selects a directory -->
            </tbody>
        </table>
  </div>
    <div style="margin-top:12px;">
        <button id="export-mapping">Export image mapping (JSON)</button>
        <input type="file" id="import-mapping" accept="application/json" style="display:none;"/>
        <button id="import-mapping-btn">Import image mapping</button>
        <button id="forget-saved-dir" style="margin-left:8px;">Forget saved directory</button>
    </div>

        <script>
            // Client-side image mapping stored in localStorage under key 'cam360_image_map'
            const STORAGE_KEY = 'cam360_image_map';
            function loadMap(){{
                // Safely parse stored mapping; fall back to empty object on error
                try {{
                    return JSON.parse(localStorage.getItem(STORAGE_KEY) || '{{}}');
                }} catch (e) {{
                    return {{}};
                }}
            }}
            function saveMap(m){{ localStorage.setItem(STORAGE_KEY, JSON.stringify(m)); }}

            function setPreview(rowId, dataUrl){{
                const preview = document.getElementById('img-preview-'+rowId);
                if(!preview) return;
                if(dataUrl){{ preview.innerHTML = `<img src="${{dataUrl}}" style="max-width:120px; max-height:80px; display:block;"/>`;
                    document.querySelector(`button.img-button[data-rowid="${{rowId}}"]`).textContent = 'Replace image';
                }} else {{ preview.innerHTML = ''; document.querySelector(`button.img-button[data-rowid="${{rowId}}"]`).textContent = 'Choose image'; }}
            }}

            function init(){{
                const map = loadMap();
                // initialize previews
                document.querySelectorAll('.img-input').forEach(input=>{{
                    const rowId = input.dataset.rowid;
                    if(map[rowId]) setPreview(rowId, map[rowId]);
                    input.addEventListener('change', ev=>{{
                        const f = ev.target.files[0];
                        if(!f) return;
                        const reader = new FileReader();
                        reader.onload = ()=>{{
                            map[rowId] = reader.result;
                            saveMap(map);
                            setPreview(rowId, reader.result);
                        }};
                        reader.readAsDataURL(f);
                    }});
                }});

                // button to trigger file input
                document.querySelectorAll('.img-button').forEach(btn=>{{
                    btn.addEventListener('click', ev=>{{
                        const rid = ev.target.dataset.rowid;
                        const inp = document.querySelector(`.img-input[data-rowid="${{rid}}"]`);
                        if(inp) inp.click();
                    }});
                }});

                // export mapping
                document.getElementById('export-mapping').addEventListener('click', ()=>{{
                    const data = JSON.stringify(loadMap());
                    const blob = new Blob([data], {{type:'application/json'}});
                    const url = URL.createObjectURL(blob);
                    const a = document.createElement('a'); a.href = url; a.download = 'cam360_image_map.json'; document.body.appendChild(a); a.click(); a.remove(); URL.revokeObjectURL(url);
                }});

                // import mapping
                document.getElementById('import-mapping-btn').addEventListener('click', ()=>{{
                    document.getElementById('import-mapping').click();
                }});
                document.getElementById('import-mapping').addEventListener('change', ev=>{{
                    const f = ev.target.files[0]; if(!f) return;
                    const r = new FileReader(); r.onload = ()=>{{
                        try{{ const parsed = JSON.parse(r.result); const cur = loadMap(); Object.assign(cur, parsed); saveMap(cur); // update previews
                            Object.keys(parsed).forEach(k=> setPreview(k, cur[k]));
                            alert('Imported image mapping.');
                        }}catch(e){{ alert('Failed to import JSON: '+e); }}
                    }}; r.readAsText(f);
                }});
                // Hide 'Reference GUID' and 'Start presets' columns by header text
                (function hideColumnsByHeader(){{
                    const hideNames = new Set(['Reference GUID', 'Start presets']);
                    const ths = Array.from(document.querySelectorAll('table thead th'));
                    const hideIdx = ths.reduce((acc, th, i) => {{
                        if(hideNames.has(th.textContent.trim())) acc.push(i);
                        return acc;
                    }}, []);
                    if(hideIdx.length===0) return;
                    const table = document.querySelector('table');
                    // hide header cells
                    hideIdx.forEach(i => {{ ths[i].style.display = 'none'; }});
                    // hide every row's cell at that index
                    table.querySelectorAll('tbody tr').forEach(row => {{
                        const cells = Array.from(row.children);
                        hideIdx.forEach(i => {{ if(cells[i]) cells[i].style.display = 'none'; }});
                    }});
                }})();
            }}
            document.addEventListener('DOMContentLoaded', init);
        </script>
</body>
</html>
'''
    return html_doc


def main() -> None:
    p = argparse.ArgumentParser(description='Scan CAM360 JSON files and produce HTML table')
    p.add_argument('--source', '-s', required=False,
                   default=r'C:\Users\User1\AppData\Roaming\Autodesk\CAM360\libraries\Local',
                   help='Root folder to scan for .json files')
    p.add_argument('--output', '-o', required=False, default='cam360_data.html', help='Output HTML file')
    p.add_argument('--csv', required=False, help='Also write CSV output to this path')
    p.add_argument('--summary', required=False, help='Also write JSON summary to this path')
    args = p.parse_args()

    if not os.path.isdir(args.source):
        print(f"Source folder does not exist: {args.source}")
        print('If your CAM360 data is in a different user account, provide the --source path.')
        return

    files = list(find_json_files(args.source))
    headers, rows = collect_rows(files)
    doc = render_html(headers, rows, title='CAM360 JSON - Combined')

    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(doc)

    print(f'Wrote HTML output to: {args.output} (scanned {len(files)} .json files)')

    # optional CSV output
    if getattr(args, 'csv', None):
        try:
            with open(args.csv, 'w', encoding='utf-8', newline='') as cf:
                w = csv.writer(cf)
                w.writerow(headers)
                for r in rows:
                    w.writerow([r.get(h, '') for h in headers])
            print(f'Wrote CSV output to: {args.csv}')
        except Exception as e:
            print(f'Failed to write CSV {args.csv}: {e}')

    # optional summary output
    if getattr(args, 'summary', None):
        try:
            summary = {
                'num_files': len(rows),
                'columns': headers,
                'sample_rows': [ {h: r.get(h, '') for h in headers} for r in rows[:5] ]
            }
            with open(args.summary, 'w', encoding='utf-8') as sf:
                json.dump(summary, sf, indent=2, ensure_ascii=False)
            print(f'Wrote summary JSON to: {args.summary}')
        except Exception as e:
            print(f'Failed to write summary {args.summary}: {e}')


if __name__ == '__main__':
    main()

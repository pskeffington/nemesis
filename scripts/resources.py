"""Evaluate existing G03 observations offline. Never sample the running host."""
import json
import math
from pathlib import Path
from statistics import median
import sys


def evaluate(data):
    if set(data) != {'baseline', 'candidate'}:
        raise ValueError('both configurations required')
    result = {}
    conditions = set()
    boots = set()
    for role, runs in data.items():
        if len(runs) != 3:
            raise ValueError('three independent runs per role required')
        rows = []
        for run in runs:
            if (run["models_loaded"] is not False or type(run["idle_seconds"]) is not int
                    or run["idle_seconds"] < 300 or not run["conditions"]):
                raise ValueError('unload models and wait at least five idle minutes')
            if not run['sample'] or run['sample'] in boots:
                raise ValueError('use unique anonymous run labels')
            boots.add(run['sample'])
            conditions.add((run['conditions'], run['total_kib']))
            keys = ('total_kib', 'available_kib', 'cpu_percent', 'gpu_mib', 'temperature_c')
            total, available, cpu, gpu, temperature = (run[k] for k in keys)
            if not all(type(run[k]) in (float, int) and math.isfinite(run[k]) for k in keys):
                raise ValueError('invalid metric')
            if not (total > 0 and 0 <= available <= total and 0 <= cpu <= 100 and gpu >= 0):
                raise ValueError('metric out of range')
            rows.append(((total-available)/1024, cpu, gpu, temperature))
        result[role] = dict(zip(('used_mib', 'cpu_percent', 'gpu_mib', 'temperature_c'),
                                map(median, zip(*rows))))
    if len(conditions) != 1:
        raise ValueError('incomparable measurement conditions')
    result['below_budget'] = result['candidate']['used_mib'] < 2048
    return result


if __name__ == '__main__':
    print(json.dumps(evaluate(json.loads(Path(sys.argv[1]).read_text())), indent=2))

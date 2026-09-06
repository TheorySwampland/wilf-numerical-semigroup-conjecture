"""Run the complete positive three-arm core certificate and bind its inputs.

The C++ program regenerates the entire paper domain, records every negative
geometry orbit, and applies the degree, actual-weight box, and cyclic-label
criteria. This wrapper compiles it and atomically stores the result with hashes.
"""

import argparse
import hashlib
import json
import resource
import subprocess
import tempfile
import time
from pathlib import Path


def sha256(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--work-directory', type=Path,
                    help='Keep the executable and complete shape stream here.')
parser.add_argument('--output', type=Path,
                    default=Path(__file__).with_suffix('.json'))
args = parser.parse_args()
started = time.process_time()
source_directory = Path(__file__).resolve().parent
work = args.work_directory or Path(tempfile.mkdtemp(prefix='wilf-positive-branched-'))
work.mkdir(parents=True, exist_ok=True)
sources = [source_directory / name for name in (
    'positive-branched-core.py', 'positive-branched-core.cpp',
    'positive-branched-core-budget.md', 'branched-core-budget.md',
    'carry-bound.md', 'axis-carry-bound.md', 'planar-core.md',
)]
before = {path.name: sha256(path) for path in sources}
binary = work / 'positive-branched-core'
records = work / 'records.txt'
raw_result = work / 'result.raw.json'
compile_command = ['clang++', '-std=c++20', '-O3', '-Wall', '-Wextra', '-pedantic',
                   str(source_directory / 'positive-branched-core.cpp'), '-o', str(binary)]
subprocess.run(compile_command, check=True)
child_before = resource.getrusage(resource.RUSAGE_CHILDREN)
subprocess.run([str(binary), str(records), str(raw_result)], check=True)
child_after = resource.getrusage(resource.RUSAGE_CHILDREN)
result = json.loads(raw_result.read_text())
if result.get('complete') is not True:
    raise SystemExit('The mathematical program did not complete; no result saved.')
if result.get('certificate_pass') != (result['class_counts'][3] == 0):
    raise SystemExit('Inconsistent certificate status; no result saved.')
after = {path.name: sha256(path) for path in sources}
if after != before:
    raise SystemExit('An input changed during execution; no bound result saved.')
result['input_sha256'] = before
result['record_stream'] = {
    'format': 'BRANCHED_CORE_RECORDS_V1',
    'sha256': sha256(records),
    'bytes': records.stat().st_size,
}
result['process_usage'] = {
    'cpp_user_seconds': child_after.ru_utime - child_before.ru_utime,
    'cpp_system_seconds': child_after.ru_stime - child_before.ru_stime,
    'cpp_total_seconds': child_after.ru_utime + child_after.ru_stime
                         - child_before.ru_utime - child_before.ru_stime,
    'orchestrator_seconds': time.process_time() - started,
    'compilation_included_in_cpp_usage': False,
}
args.output.parent.mkdir(parents=True, exist_ok=True)
temporary = args.output.with_name(args.output.name + '.tmp')
temporary.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
temporary.replace(args.output)
print(f'Saved {args.output}; complete shape stream: {records}')

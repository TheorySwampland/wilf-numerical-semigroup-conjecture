"""Complete finite certificate for the planar triple-support core criterion.

The paper domain is proved in planar-core-budget.md. The finite certificate
interface, symmetry and exact arithmetic are documented in planar-core.md.
Only the Python standard library and a C++20 compiler are required.
Outputs are written only after all geometry and cyclic-label branches finish.
"""

import argparse
import hashlib
import json
import resource
import shutil
import subprocess
import tempfile
import time
from collections import Counter
from functools import lru_cache
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--work-directory', type=Path,
                    help='Retain the complete geometry stream and label input here.')
parser.add_argument('--output', type=Path,
                    default=Path(__file__).with_suffix('.json'))
args = parser.parse_args()
work = args.work_directory or Path(tempfile.mkdtemp(prefix='wilf-planar-core-'))
work.mkdir(parents=True, exist_ok=True)
resource.setrlimit(resource.RLIMIT_CPU, (45, 46))
started = time.process_time()

def guard():
    if time.process_time() >= 44:
        raise SystemExit('CPU guard: incomplete; no completion certificate written')

def sha256_file(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()

def shapes(prefix=(), bound=7):
    if prefix:
        yield prefix
    for width in range(1, min(bound, 7-len(prefix))+1):
        yield from shapes(prefix+(width,), width)

def axis_lower(length):
    return max({1: -4, 2: -5}.get(length, -6), length-10)

counts = Counter()
remaining = []
for rows in shapes():
    guard()
    points = {(x, y) for y, width in enumerate(rows) for x in range(width)}
    heights = {}
    for x, y in sorted(points, key=lambda p: sum(p), reverse=True):
        heights[x, y] = max(heights.get((x+1, y), -1), heights.get((x, y+1), -1))+1
    degree = max(map(sum, points))
    boundary = sum(h*((x+2)*((x+1,y) not in points)+(y+2)*((x,y+1) not in points)) for (x,y),h in heights.items())
    count = len(points)
    core = 2*sum(heights.values())+boundary-2*count
    triangular = count == (degree+1)*(degree+2)//2
    xy_lower = -count-degree-(3 if triangular else 2)
    side_lower = (axis_lower(rows[0]), axis_lower(len(rows)))
    lower = core+xy_lower+sum(side_lower)
    counts['all'] += 1
    counts[f'degree_{degree}'] += 1
    if lower < 0:
        counts['unpaid_by_lower'] += 1
        counts[f'unpaid_degree_{degree}'] += 1
        remaining.append({'rows': rows, 'degree': degree, 'size': count, 'core': core,
                          'xy_lower': xy_lower, 'side_lower': side_lower, 'lower': lower})
    else:
        counts['paid_by_lower'] += 1

assert counts['all'] == 1429
core_counts = dict(counts)
cores = remaining

envelopes = []
for core in cores:
    t, size, capital = core['degree'], core['size'], core['core']
    a, b = core['side_lower']
    xy_cap = -capital-a-b-1
    length = t+3
    while -size+(length-t-1)*(length-t-2)//2-length-1 <= xy_cap:
        length += 1
    xy_degree = length-1
    side_cap = [-capital-core['xy_lower']-other-1 for other in (b,a)]
    side_degree = []
    for cap in side_cap:
        length = 4
        while 8*length*length-56*length-49 <= 24*cap:
            length += 1
        side_degree.append(length-1)
    envelopes.append({'rows': core['rows'], 'pure_capacity_max': -core['lower']-1,
                      'xy_cap': xy_cap, 'xy_degree': xy_degree, 'xy_boundary': xy_cap+size+xy_degree+1,
                      'side_cap': side_cap, 'side_degree': side_degree,
                      'side_boundary': [cap+2*(degree+1) for cap,degree in zip(side_cap,side_degree)]})

degree = max(max(item['side_degree']+[item['xy_degree']]) for item in envelopes)
boundary = max(max(item['side_boundary']+[item['xy_boundary']]) for item in envelopes)

@lru_cache(None)
def count(row, width, block, spent):
    guard()
    total = int(spent+(row+2)*width*(width-1)//2 <= boundary)
    for following in range(1, min(width, degree-row)+1):
        gap = width-following
        extra = (row+2)*gap*(gap-1)//2
        if following == width:
            extra += (width+1)*block
            next_block = block+1
        else:
            next_block = 1
        if spent+extra <= boundary:
            total += count(row+1, following, next_block, spent+extra)
    return total

total = sum(count(0,w,1,0) for w in range(1,degree+2))
envelope_counts = {'global_degree': degree, 'global_boundary': boundary,
                   'all_global_envelope_planes': total,
                   'max_xy_degree': max(item['xy_degree'] for item in envelopes),
                   'max_side_degree': max(max(item['side_degree']) for item in envelopes),
                   'max_xy_cap': max(item['xy_cap'] for item in envelopes),
                   'max_side_cap': max(max(item['side_cap']) for item in envelopes)}
LIMIT, BOUNDARY = degree, boundary

def heights(rows):
    out = [None]*len(rows)
    following = ()
    total = 0
    for y in range(len(rows)-1, -1, -1):
        current = [0]*rows[y]
        east = -1
        for x in range(rows[y]-1, -1, -1):
            north = following[x] if x < len(following) else -1
            value = max(east, north)+1
            current[x] = value
            total += value
            east = value
        out[y] = current
        following = current
    return out, total

profiles = {}
core_data = []
for core, envelope in zip(cores, envelopes):
    assert core['rows'] == envelope['rows']
    rows = core['rows']
    hh, _ = heights(rows)
    targets = [tuple(value+1 for value in hh[0]), tuple(row[0]+1 for row in hh)]
    keys = []
    for target, cap in zip(targets, envelope['side_cap']):
        if target not in profiles:
            profiles[target] = {'id': len(profiles), 'cap': cap, 'planes': []}
        else:
            profiles[target]['cap'] = max(profiles[target]['cap'], cap)
        keys.append(profiles[target]['id'])
    core_data.append({'core': core, 'envelope': envelope, 'heights': hh, 'profiles': keys, 'xy_planes': []})

counts = Counter()
planes = []
profile_items = list(profiles.items())
max_profile_cap = max(item['cap'] for item in profiles.values())
max_core_degree = max(core['degree'] for core in cores)
max_xy_cap = max(item['xy_cap'] for item in envelopes)

def visit(rows, boundary):
    counts['global_envelope_planes'] += 1
    if counts['global_envelope_planes'] % 1024 == 0:
        guard()
    hh, total = heights(rows)
    size = sum(rows)
    F = total+boundary-size
    degree = max(y+width-1 for y,width in enumerate(rows))
    full_axis_G = F-sum(hh[0])
    partial = sum(sum(row[:max(0,max_core_degree-y+1)]) for y,row in enumerate(hh))
    possible_side = full_axis_G <= max_profile_cap
    possible_xy = F-partial <= max_xy_cap
    if not (possible_side or possible_xy):
        return
    counts['generic_survivors'] += 1
    profile_matches = []
    xy_matches = []
    if possible_side:
        prefix = [0]
        for value in hh[0]:
            prefix.append(prefix[-1]+value)
        width = rows[0]
        next_width = rows[1] if len(rows)>1 else 0
        for target, data in profile_items:
            q = len(target)
            if width < q:
                continue
            G = F-prefix[q]
            if G > data['cap']:
                continue
            correction = 0
            for x, upper in enumerate(target):
                delta = max(upper-hh[0][x],0)
                if delta:
                    correction += ((x+2)*(x+1 == width)+2*(x >= next_width))*delta
            g = G+correction
            if g <= data['cap']:
                profile_matches.append((data,g))
    if possible_xy:
        for data in core_data:
            envelope = data['envelope']
            if degree > envelope['xy_degree'] or len(rows) < len(data['core']['rows']):
                continue
            erows = data['core']['rows']
            if any(a>b for a,b in zip(erows,rows)):
                continue
            hsum = 0
            correction = 0
            for y, width in enumerate(erows):
                next_width = rows[y+1] if y+1<len(rows) else 0
                for x in range(width):
                    hp = hh[y][x]
                    hsum += hp
                    if hp == data['heights'][y][x]:
                        correction += (x+2)*(x+1 == rows[y])+(y+2)*(x >= next_width)
            g = F-hsum+correction
            if g <= envelope['xy_cap']:
                xy_matches.append((data,g))
    if profile_matches or xy_matches:
        plane_id = len(planes)
        planes.append({'rows': rows, 'degree': degree, 'A': boundary, 'F': F})
        for data,g in profile_matches:
            data['planes'].append((plane_id,g))
        for data,g in xy_matches:
            data['xy_planes'].append((plane_id,g))

def generate(rows, block, spent):
    y = len(rows)-1
    width = rows[-1]
    terminal = spent+(y+2)*width*(width-1)//2
    if terminal <= BOUNDARY:
        visit(rows,terminal)
    for following in range(1,min(width,LIMIT-y)+1):
        gap = width-following
        extra = (y+2)*gap*(gap-1)//2
        if following == width:
            extra += (width+1)*block
            next_block = block+1
        else:
            next_block = 1
        if spent+extra <= BOUNDARY:
            generate(rows+(following,),next_block,spent+extra)

for width in range(1,LIMIT+2):
    generate((width,),1,0)

assert counts['global_envelope_planes'] == total
summary = []
for data in core_data:
    side_counts = []
    for profile_id, cap, degree in zip(data['profiles'],data['envelope']['side_cap'],data['envelope']['side_degree']):
        profile = next(item for item in profiles.values() if item['id'] == profile_id)
        side_counts.append(sum(g <= cap and planes[pid]['degree'] <= degree for pid,g in profile['planes']))
    summary.append({'rows': data['core']['rows'], 'xy_planes': len(data['xy_planes']), 'side_planes': side_counts})
plane_counts = dict(counts)
plane_summary = summary
plane_table = planes
profile_table = [{'target': target, **data} for target, data in profile_items]
data = {'planes': plane_table, 'profiles': profile_table, 'cores': core_data}
profiles = {item['id']: item for item in profile_table}

geometry_record_path = work/'geometry-records.txt'
geometry_record_stream = geometry_record_path.open('w')
record_hashes = [hashlib.sha256() for _ in range(3)]

def plane(rows):
    width = rows[0]
    ux = [0]*(width+1)
    uy = [0]*(len(rows)+1)
    for y,w in enumerate(rows):
        total = w+y+1
        for a in range(1,w+1):
            ux[a] = max(ux[a],total)
    upper = 0
    for y in range(len(rows)-1,-1,-1):
        upper = max(upper,rows[y]+y+1)
        uy[y+1] = upper
    sx = sum(w*(w+1)//2 for w in rows)
    sy = sum((y+1)*w for y,w in enumerate(rows))
    size = sum(rows)
    return {'rows':tuple(rows),'ux':ux,'uy':uy,'nx':width,'ny':len(rows),
            'sx':sx,'sy':sy,'size':size,'Jprime':sx+sy-2*size,
            'degree':max(w+y-1 for y,w in enumerate(rows))}

def transpose(rows):
    return tuple(sum(w>x for w in rows) for x in range(rows[0]))

planes = [plane(item['rows']) for item in data['planes']]
counts = Counter()
records = []
unpaid = []

for core_index,item in enumerate(data['cores']):
    erows = tuple(item['core']['rows'])
    if len(erows) == 1 or erows[0] == 1:
        counts['axis_core_omitted_by_previous_theorem'] += 1
        continue
    erows_t = transpose(erows)
    if erows > erows_t:
        counts['transposed_core_omitted'] += 1
        continue
    symmetric_core = erows == erows_t
    ee = plane(erows)
    epure = ([0]+[value+1 for value in ee['ux'][1:]],
             [0]+[value+1 for value in ee['uy'][1:]],
             [0,ee['degree']+3])
    cp_cap = item['envelope']['pure_capacity_max']
    tail = 0
    while (tail+1)*tail <= cp_cap:
        tail += 1
    options_cache = [{},{},{}]

    def options(axis,pid_a,pid_b):
        key = (pid_a,pid_b)
        cache = options_cache[axis]
        if key in cache:
            return cache[key]
        pa,pb = planes[pid_a],planes[pid_b]
        direction_a,direction_b = (('x','x'),('y','x'),('y','y'))[axis]
        va,vb = pa['u'+direction_a],pb['u'+direction_b]
        low = min(len(va),len(vb))-1
        high = max(len(va),len(vb))-1
        vc = epure[axis]
        up = [0]*(high+1)
        for a in range(1,high+1):
            up[a] = max(va[a] if a<len(va) else 0,vb[a] if a<len(vb) else 0,vc[a] if a<len(vc) else 0)
        out = []
        for delta in range(tail+1):
            n = high+delta
            cp = delta*(delta-1)
            cp += sum(max(n,up[a])-a for a in range(low+1,high+1))
            if not delta:
                cp += (n+1)*max(up[n]-n,0)
            if cp <= cp_cap:
                out.append((cp,n))
        answer = sorted(out)
        cache[key] = answer
        return answer

    groups = [sorted(item['xy_planes'],key=lambda pair:pair[1])]
    for profile_id,cap,degree in zip(item['profiles'],item['envelope']['side_cap'],item['envelope']['side_degree']):
        groups.append(sorted(((pid,g) for pid,g in profiles[profile_id]['planes'] if g<=cap and planes[pid]['degree']<=degree),key=lambda pair:pair[1]))
    if not all(groups):
        continue
    local = Counter()
    for p0,g0 in groups[0]:
        xy = planes[p0]
        xy_t = transpose(xy['rows']) if symmetric_core else None
        if symmetric_core and xy['rows'] > xy_t:
            continue
        symmetric_xy = symmetric_core and xy['rows'] == xy_t
        for p1,g1 in groups[1]:
            remaining = -item['core']['core']-g0-g1
            if remaining <= groups[2][0][1]:
                break
            ox = options(0,p0,p1)
            if not ox:
                continue
            min_x = ox[0][0]
            if remaining-min_x <= groups[2][0][1]:
                continue
            xz = planes[p1]
            for p2,g2 in groups[2]:
                budget = remaining-g2
                if budget <= min_x:
                    break
                if symmetric_xy and xz['rows'] > planes[p2]['rows']:
                    continue
                local['plane_triples_after_x_minimum'] += 1
                if local['plane_triples_after_x_minimum'] % 1024 == 0:
                    guard()
                oy,oz = options(1,p0,p2),options(2,p1,p2)
                if not oy or not oz or min_x+oy[0][0]+oz[0][0] >= budget:
                    continue
                yz = planes[p2]
                base_m = 1+xy['size']+xz['size']+yz['size']+ee['size']
                base_a = (xy['sx']+xz['sx']+ee['sx'],xy['sy']+yz['sx']+ee['sy'],xz['sy']+yz['sy']+ee['size'])
                jax = xy['size']+xz['size']+yz['size']+2*ee['size']
                base_jprime = xy['Jprime']+xz['Jprime']+yz['Jprime']+ee['sx']+ee['sy']-ee['size']
                base_degree = max(xy['degree']+2,xz['degree']+2,yz['degree']+2,ee['degree']+3)
                equal_sides = symmetric_xy and xz['rows'] == yz['rows']
                for cx,nx in ox:
                    if cx+oy[0][0]+oz[0][0] >= budget:
                        break
                    for cy,ny in oy:
                        if cx+cy+oz[0][0] >= budget:
                            break
                        if equal_sides and nx>ny:
                            continue
                        for cz,nz in oz:
                            cp = cx+cy+cz
                            if cp >= budget:
                                break
                            local['negative_shape_orbits'] += 1
                            capital = jax-budget+cp
                            jprime = base_jprime+sum((n-1)*(n-2)//2 for n in (nx,ny,nz))
                            m = base_m+nx+ny+nz
                            ax,ay,az = (base_a[i]+n*(n+1)//2 for i,n in enumerate((nx,ny,nz)))
                            product = nx*ny*nz
                            numerator = 3*m*product-4*(ax*ny*nz+ay*nx*nz+az*nx*ny)
                            degree = max(base_degree,nx,ny,nz)
                            record = [core_index,p0,p1,p2,nx,ny,nz,m,capital,jprime,numerator,degree]
                            if capital >= jprime:
                                local['degree_paid'] += 1
                                classification = 0
                            elif numerator >= 0 and numerator*degree*(m+1) > (m-2)*m*product:
                                local['weight_box_paid'] += 1
                                classification = 1
                            else:
                                local['unpaid'] += 1
                                classification = 2
                                unpaid.append(record)
                            line = ' '.join(map(str, record+[classification]))+'\n'
                            geometry_record_stream.write(line)
                            record_hashes[classification].update(line.encode())
    counts.update(local)
    records.append({'rows':erows,'counts':local,'axis_cache_sizes':[len(cache) for cache in options_cache]})

assert counts['negative_shape_orbits'] == counts['degree_paid']+counts['weight_box_paid']+counts['unpaid']
geometry_record_stream.close()
geometry_counts = dict(counts)

def write_table(out, magic, count):
    if magic:
        print(magic, file=out)
    print(len(core_data), len(plane_table), count, file=out)
    for item in core_data:
        rows = item['core']['rows']
        print(len(rows), *rows, file=out)
    for item in plane_table:
        rows = item['rows']
        print(len(rows), *rows, file=out)

geometry_input = work/'geometry-input.txt'
with geometry_input.open('w') as out:
    write_table(out, 'PLANAR_CORE_RECORDS_V1', counts['negative_shape_orbits'])
    with geometry_record_path.open() as stream:
        shutil.copyfileobj(stream, out)
label_input = work/'label-input.txt'
with label_input.open('w') as out:
    write_table(out, '', len(unpaid))
    for record in unpaid:
        print(*record, file=out)
guard()
generator_cpu_seconds = time.process_time()

label_source = Path(__file__).with_name('planar-core-label.cpp')
label_binary = work/'planar-core-label'
subprocess.run(['clang++', '-std=c++20', '-O3', '-Wall', '-Wextra',
                str(label_source), '-o', str(label_binary)], check=True)
label_output = work/'label-result.json'
subprocess.run([str(label_binary), str(label_input), str(label_output)], check=True)
label_result = json.loads(label_output.read_text())
assert label_result['complete'] and label_result['feasible_shapes'] == 0
assert label_result['shape_count'] == counts['unpaid'] == label_result['rejected_shapes']
result = {
    'complete': True,
    'criterion': 'Four generators; an original complete canonical Apery shape whose triple-support points have one common coordinate equal to one',
    'source_sha256': sha256_file(Path(__file__)),
    'label_source_sha256': sha256_file(label_source),
    'geometry_input_sha256': sha256_file(geometry_input),
    'label_input_sha256': sha256_file(label_input),
    'record_sha256_by_class': [digest.hexdigest() for digest in record_hashes],
    'core_counts': core_counts,
    'envelope_counts': envelope_counts,
    'plane_counts': plane_counts,
    'retained_planes': len(plane_table),
    'profile_count': len(profile_table),
    'geometry_counts': geometry_counts,
    'geometry_by_core': records,
    'core_envelopes': [{'core': core, 'envelope': env} for core, env in zip(cores,envelopes)],
    'plane_summary': plane_summary,
    'label_result': label_result,
    'cpu_soft_seconds': 45, 'cpu_hard_seconds': 46, 'cpu_active_seconds': 44,
    'generator_cpu_seconds': generator_cpu_seconds,
    'body_cpu_seconds': time.process_time()-started,
    'cpu_seconds': time.process_time(),
    'cpu_sampling_scope': 'Python process before final serialization; C++ mathematics CPU is recorded separately; compiler and uv launcher are not mathematical program executions',
    'peak_rss_mib': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/(1024*1024),
    'error': [],
}
args.output.write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps({key: result[key] for key in
                 ('complete','core_counts','envelope_counts','plane_counts',
                  'retained_planes','profile_count','geometry_counts','cpu_seconds',
                  'geometry_input_sha256')}, indent=2))

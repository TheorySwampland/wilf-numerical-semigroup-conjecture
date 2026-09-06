// Independent verification of the complete original-B record stream.
// Domain exhaustion is established by the separately audited primary generator.
// This program independently checks every supplied B and all necessary labels.
// Build on macOS: clang++ -std=c++20 -O3 -Wno-deprecated-declarations <source> -o <binary>
// Run only under the research coordinator's exclusive mathematical-run schedule.
#include <CommonCrypto/CommonDigest.h>
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <ctime>
#include <fstream>
#include <functional>
#include <iomanip>
#include <iostream>
#include <limits>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <sys/resource.h>
#include <vector>

using Integer = long long;
using Rows = std::vector<int>;
using Key = std::array<int, 7>;
using Record = std::array<Integer, 13>;

[[noreturn]] void fail(const std::string& message) { throw std::runtime_error(message); }
void require(bool condition, const std::string& message) { if (!condition) fail(message); }
double cpu() { return double(std::clock()) / CLOCKS_PER_SEC; }
void guard() { require(cpu() < 89.0, "active CPU guard: incomplete"); }

struct Digest {
    CC_SHA256_CTX context;
    Digest() { require(CC_SHA256_Init(&context) == 1, "SHA initialization"); }
    void add(const char* data, std::size_t count) {
        require(count <= std::numeric_limits<CC_LONG>::max(), "SHA chunk too large");
        require(CC_SHA256_Update(&context, data, CC_LONG(count)) == 1, "SHA update");
    }
    void add(const std::string& data) { add(data.data(), data.size()); }
    std::string finish() const {
        auto copy = context;
        unsigned char output[CC_SHA256_DIGEST_LENGTH];
        require(CC_SHA256_Final(output, &copy) == 1, "SHA finalization");
        std::ostringstream text;
        text << std::hex << std::setfill('0');
        for (unsigned char c : output) text << std::setw(2) << unsigned(c);
        return text.str();
    }
};

std::string file_digest(const std::string& path) {
    std::ifstream input(path, std::ios::binary);
    require(bool(input), "cannot open hash input: " + path);
    Digest hash;
    std::array<char, 65536> buffer;
    while (input) {
        input.read(buffer.data(), buffer.size());
        hash.add(buffer.data(), std::size_t(input.gcount()));
    }
    require(input.eof(), "hash read failure: " + path);
    return hash.finish();
}

std::vector<Integer> parse_line(const std::string& line) {
    std::vector<Integer> values;
    const char* current = line.data();
    const char* end = current + line.size();
    while (current != end) {
        if (!values.empty()) { require(*current == ' ', "noncanonical separator"); ++current; }
        require(current != end, "trailing record separator");
        bool negative = *current == '-';
        if (negative) ++current;
        require(current != end && *current >= '0' && *current <= '9', "noninteger token");
        Integer value = 0;
        const char* first = current;
        while (current != end && *current >= '0' && *current <= '9') {
            require(value <= (std::numeric_limits<Integer>::max() - 9) / 10, "integer overflow");
            value = value * 10 + (*current++ - '0');
        }
        require(current - first == 1 || *first != '0', "noncanonical leading zero");
        require(!negative || value != 0, "negative zero");
        values.push_back(negative ? -value : value);
    }
    return values;
}

std::string next_line(std::ifstream& input) {
    std::string line;
    require(bool(std::getline(input, line)), "unexpected end of record stream");
    return line;
}

Rows read_rows(std::ifstream& input, int degree_limit) {
    auto numbers = parse_line(next_line(input));
    require(numbers.size() >= 2 && numbers[0] == Integer(numbers.size() - 1), "row length header");
    Rows rows;
    for (std::size_t y = 1; y < numbers.size(); ++y) {
        require(numbers[y] >= 1 && numbers[y] + Integer(y) - 2 <= degree_limit, "plane degree bound");
        require(y == 1 || numbers[y] <= numbers[y - 1], "rows are not nonincreasing");
        rows.push_back(int(numbers[y]));
    }
    return rows;
}

Rows transpose(const Rows& rows) {
    Rows result(rows.front(), 0);
    for (int width : rows) for (int x = 0; x < width; ++x) ++result[x];
    return result;
}

struct Plane {
    Rows rows;
    std::vector<std::vector<int>> height;
    int size = 0, degree = 0, boundary = 0, height_sum = 0, F = 0;
};

Plane plane(const Rows& rows) {
    Plane result;
    result.rows = rows;
    std::vector<std::array<int, 2>> corners;
    for (int y = 0; y < int(rows.size()); ++y) {
        if (y + 1 == int(rows.size()) || rows[y + 1] < rows[y]) corners.push_back({rows[y] - 1, y});
    }
    for (int y = 0; y < int(rows.size()); ++y) {
        result.height.emplace_back(rows[y], 0);
        for (int x = 0; x < rows[y]; ++x) {
            int height = -1;
            for (auto corner : corners) if (corner[0] >= x && corner[1] >= y)
                height = std::max(height, corner[0] + corner[1] - x - y);
            require(height >= 0, "no dominating planar corner");
            result.height[y][x] = height;
            result.height_sum += height;
            result.boundary += height * ((x + 2) * (x + 1 == rows[y])
                + (y + 2) * (y + 1 == int(rows.size()) || x >= rows[y + 1]));
            ++result.size;
            result.degree = std::max(result.degree, x + y);
        }
    }
    result.F = result.height_sum + result.boundary - result.size;
    return result;
}

int axis_lower(int q) { return std::max(q == 1 ? -4 : q == 2 ? -5 : -6, q - 10); }
int core_lower(const Plane& p) {
    bool triangle = p.size == (p.degree + 1) * (p.degree + 2) / 2;
    return 2 * p.height_sum + p.boundary - 2 * p.size - p.size - p.degree
        - (triangle ? 3 : 2) + axis_lower(p.rows.front()) + axis_lower(int(p.rows.size()));
}

struct Point {
    int x, y, z, degree;
    int at(int axis) const { return axis == 0 ? x : axis == 1 ? y : z; }
};

struct Statistics {
    Integer shape_count = 0, point_count = 0, core_count = 0, paid_core_count = 0;
    std::array<Integer, 3> classifications{};
    std::array<Integer, 3> solved_axis{};
    Integer pairs = 0, moment_candidates = 0, nonunit_candidates = 0;
    Integer collision_points = 0, feasible = 0, reduced_modulus_one_shapes = 0;
    int min_m = 602, max_m = 0, max_degree = 0, max_coordinate = 0;
    std::map<int, std::array<Integer, 3>> by_core;
    std::map<int, Integer> label_gcd;
    Integer all_envelope_degree_planes = 0, boundary_envelope_planes = 0;
    int envelope_degree = 0, envelope_boundary = 0;
    std::vector<std::array<std::vector<std::array<int, 2>>, 3>> admissible_planes;
};

struct Envelope {
    int xy_cap, xy_degree;
    std::array<int, 2> side_cap, side_degree;
};

// Sum actual planar-point capacities after inserting the triple-support
// successors. The primary source instead subtracts a height sum and adds a
// boundary correction. Both use the original plane, not a separately labelled B.
int planar_net(const Plane& p, const Plane* core, const Rows* target) {
    int capacity = 0;
    for (int y = 0; y < int(p.rows.size()); ++y) for (int x = 0; x < p.rows[y]; ++x) {
        int boundary = (x + 2) * (x + 1 == p.rows[y])
            + (y + 2) * (y + 1 == int(p.rows.size()) || x >= p.rows[y + 1]);
        int height = p.height[y][x];
        bool affected = core ? y < int(core->rows.size()) && x < core->rows[y]
            : y == 0 && x < int(target->size());
        if (affected) height = std::max(height, core ? core->height[y][x] + 1 : (*target)[x]);
        else ++boundary;
        capacity += boundary * height;
    }
    return capacity - p.size;
}

void independent_planes(const std::vector<Plane>& cores, const std::vector<Plane>& supplied,
                        const std::set<Rows>& supplied_rows, Statistics& statistics) {
    std::vector<Envelope> envelope;
    std::vector<std::array<Rows, 2>> targets;
    std::map<Rows, int> profile_cap;
    int max_xy_cap = -1000, max_core_degree = 0;
    for (const Plane& e : cores) {
        int kappa = 2 * e.height_sum + e.boundary - 2 * e.size;
        int a = -e.size - e.degree - (e.size == (e.degree + 1) * (e.degree + 2) / 2 ? 3 : 2);
        int b = axis_lower(e.rows.front()), c = axis_lower(int(e.rows.size()));
        Envelope env{-1 - kappa - b - c, -1, {-1 - kappa - a - c, -1 - kappa - a - b}, {-1, -1}};
        // Scan every degree in the uniform paper domain, instead of stopping a
        // root-search loop at the first failure of the quadratic envelope.
        for (int degree = e.degree; degree <= 18; ++degree) {
            int distance = degree - e.degree;
            int chi = distance == 0 ? 0 : (distance - 1) * (distance - 2) / 2;
            if (-e.size + chi - degree - 1 <= env.xy_cap) env.xy_degree = degree;
        }
        for (int axis = 0; axis < 2; ++axis) for (int degree = 0; degree <= 16; ++degree)
            if (8 * degree * degree - 56 * degree - 49 <= 24 * env.side_cap[axis]) env.side_degree[axis] = degree;
        require(env.xy_degree >= e.degree && env.side_degree[0] >= 0 && env.side_degree[1] >= 0, "empty degree envelope");
        statistics.envelope_degree = std::max({statistics.envelope_degree, env.xy_degree, env.side_degree[0], env.side_degree[1]});
        statistics.envelope_boundary = std::max({statistics.envelope_boundary, env.xy_cap + e.size + env.xy_degree + 1,
            env.side_cap[0] + 2 * (env.side_degree[0] + 1), env.side_cap[1] + 2 * (env.side_degree[1] + 1)});
        std::array<Rows, 2> target;
        for (int h : e.height.front()) target[0].push_back(h + 1);
        for (const Rows& row : e.height) target[1].push_back(row.front() + 1);
        for (int axis = 0; axis < 2; ++axis) {
            auto [where, inserted] = profile_cap.emplace(target[axis], env.side_cap[axis]);
            if (!inserted) where->second = std::max(where->second, env.side_cap[axis]);
        }
        envelope.push_back(env); targets.push_back(target);
        max_xy_cap = std::max(max_xy_cap, env.xy_cap);
        max_core_degree = std::max(max_core_degree, e.degree);
    }
    int max_side_cap = -1000;
    for (const auto& [target, cap] : profile_cap) max_side_cap = std::max(max_side_cap, cap);
    std::set<Rows> retained;
    std::map<Rows, int> plane_id;
    for (int i = 0; i < int(supplied.size()); ++i) plane_id.emplace(supplied[i].rows, i);
    statistics.admissible_planes.resize(cores.size());
    Rows rows;
    std::function<void(int)> generate = [&](int maximum) {
        if (!rows.empty()) {
            ++statistics.all_envelope_degree_planes;
            // Full row-block sum, recomputed at every terminal shape; no prefix
            // boundary state or pruning is shared with the primary generator.
            int boundary = 0;
            for (int begin = 0; begin < int(rows.size()); ) {
                int end = begin + 1;
                while (end < int(rows.size()) && rows[end] == rows[begin]) ++end;
                int length = end - begin;
                boundary += (rows[begin] + 1) * length * (length - 1) / 2;
                begin = end;
            }
            for (int y = 0; y < int(rows.size()); ++y) {
                int gap = rows[y] - (y + 1 == int(rows.size()) ? 0 : rows[y + 1]);
                boundary += (y + 2) * gap * (gap - 1) / 2;
            }
            if (boundary <= statistics.envelope_boundary) {
                ++statistics.boundary_envelope_planes;
                Plane p = plane(rows);
                require(p.boundary == boundary, "direct boundary differs from full block sum");
                int core_height_cap = 0;
                for (int y = 0; y < int(rows.size()); ++y)
                    for (int x = 0; x < rows[y] && x + y <= max_core_degree; ++x) core_height_cap += p.height[y][x];
                bool possible_side = p.F - std::accumulate(p.height.front().begin(), p.height.front().end(), 0) <= max_side_cap;
                bool possible_xy = p.F - core_height_cap <= max_xy_cap;
                std::map<Rows, int> side_value;
                bool retain = false;
                if (possible_side) for (const auto& [target, cap] : profile_cap) if (rows.front() >= int(target.size())) {
                    int g = planar_net(p, nullptr, &target);
                    if (g <= cap) { side_value.emplace(target, g); retain = true; }
                }
                std::vector<std::array<int, 3>> matches;
                for (int i = 0; i < int(cores.size()); ++i) {
                    const Plane& e = cores[i]; const Envelope& env = envelope[i];
                    if (possible_xy && p.degree <= env.xy_degree && rows.size() >= e.rows.size()
                        && std::equal(e.rows.begin(), e.rows.end(), rows.begin(), [](int ew, int pw) { return ew <= pw; })) {
                        int g = planar_net(p, &e, nullptr);
                        if (g <= env.xy_cap) { retain = true; matches.push_back({i, 0, g}); }
                    }
                    for (int axis = 0; axis < 2; ++axis) {
                        auto value = side_value.find(targets[i][axis]);
                        if (value != side_value.end() && p.degree <= env.side_degree[axis] && value->second <= env.side_cap[axis])
                            matches.push_back({i, axis + 1, value->second});
                    }
                }
                if (retain) {
                    require(retained.insert(rows).second, "independent duplicate plane");
                    auto id = plane_id.find(rows);
                    require(id != plane_id.end(), "primary table omits an independently admissible plane");
                    for (auto match : matches) statistics.admissible_planes[match[0]][match[1]].push_back({id->second, match[2]});
                }
            }
            if ((statistics.all_envelope_degree_planes & 16383) == 0) guard();
        }
        int row = int(rows.size());
        for (int width = std::min(maximum, statistics.envelope_degree + 1 - row); width >= 1; --width) {
            rows.push_back(width); generate(width); rows.pop_back();
        }
    };
    generate(statistics.envelope_degree + 1);
    require(retained == supplied_rows, "independent retained plane union mismatch");
    for (auto& core : statistics.admissible_planes) for (auto& family : core) std::sort(family.begin(), family.end());
    std::cerr << "Independent planes complete: " << statistics.all_envelope_degree_planes << " degree-domain shapes, "
        << statistics.boundary_envelope_planes << " boundary-envelope shapes, " << retained.size() << " retained, CPU=" << cpu() << "\n";
}

// Euclid acts only on the reduced coprime coefficient. Modulus one is handled
// separately; neither this function nor the enumeration assumes unit labels.
int inverse(int coefficient, int modulus) {
    int a = coefficient, b = modulus, x = 1, y = 0;
    while (b) {
        int quotient = a / b;
        int next = a - quotient * b; a = b; b = next;
        next = x - quotient * y; x = y; y = next;
    }
    require(a == 1, "reduced coefficient is not invertible");
    x %= modulus;
    if (x < 0) x += modulus;
    return x;
}

void exclude_labels(const std::vector<Point>& points, const std::array<Integer, 3>& sums,
                    int m, Statistics& statistics, Integer record_index) {
    int eliminated = 0;
    for (int axis = 1; axis < 3; ++axis)
        if (std::gcd(int(sums[axis] % m), m) < std::gcd(int(sums[eliminated] % m), m)) eliminated = axis;
    int first = (eliminated + 1) % 3, second = (eliminated + 2) % 3;
    ++statistics.solved_axis[eliminated];
    int coefficient = int(sums[eliminated] % m);
    int divisor = std::gcd(coefficient, m), reduced = m / divisor;
    ++statistics.label_gcd[divisor];
    if (reduced == 1) ++statistics.reduced_modulus_one_shapes;
    int reciprocal = reduced == 1 ? 0 : inverse(coefficient / divisor, reduced);
    std::vector<int> solution(m, -1);
    for (int rhs = 0; rhs < m; rhs += divisor)
        solution[rhs] = reduced == 1 ? 0 : ((rhs / divisor) * reciprocal) % reduced;
    std::vector<bool> nonunit(m);
    for (int label = 1; label < m; ++label) nonunit[label] = std::gcd(label, m) != 1;
    // Every candidate is checked against the entire B. No forced-base pool,
    // difference-set filter, or unit-group normalization is used.
    struct LabelPoint { int first, second, eliminated; };
    std::vector<LabelPoint> label_points;
    label_points.reserve(points.size());
    for (const Point& p : points) label_points.push_back({p.at(first), p.at(second), p.at(eliminated)});
    std::array<unsigned, 602> seen{};
    unsigned stamp = 0;
    int target = (m * (m - 1) / 2) % m;
    int a = int(sums[first] % m), b = int(sums[second] % m);
    for (int u = 1; u < m; ++u) {
        for (int v = 1; v < m; ++v) {
            if (u == v) continue;
            ++statistics.pairs;
            int rhs = (target - a * u - b * v) % m;
            if (rhs < 0) rhs += m;
            int base = solution[rhs];
            if (base < 0) continue;
            for (int k = 0; k < divisor; ++k) {
                int w = base + k * reduced;
                if (w == 0 || w == u || w == v) continue;
                ++statistics.moment_candidates;
                statistics.nonunit_candidates += nonunit[u] || nonunit[v] || nonunit[w];
                if (++stamp == 0) { seen.fill(0); stamp = 1; }
                bool injective = true;
                for (const LabelPoint& p : label_points) {
                    int residue = (p.first * u + p.second * v + p.eliminated * w) % m;
                    ++statistics.collision_points;
                    if (seen[residue] == stamp) { injective = false; break; }
                    seen[residue] = stamp;
                }
                if (injective) {
                    ++statistics.feasible;
                    fail("complete cyclic label found at record " + std::to_string(record_index)
                        + ", solved axis=" + std::to_string(eliminated) + ", labels="
                        + std::to_string(u) + "," + std::to_string(v) + "," + std::to_string(w));
                }
            }
        }
        if ((u & 15) == 0) guard();
    }
}

int main(int argc, char** argv) try {
    rlimit limit{90, 91};
    require(setrlimit(RLIMIT_CPU, &limit) == 0, "cannot install CPU limit");
    require(argc == 7, "usage: <binary> <records> <output-json> <primary-source> <primary-label-source> <primary-result> <theory>");
    const double start = cpu();
    const std::string records_path = argv[1], output_path = argv[2];
    std::array<std::string, 6> bound_paths{records_path, argv[3], argv[4], argv[5], argv[6], __FILE__};
    std::array<std::string, 6> bound_hashes;
    for (int i = 0; i < 6; ++i) bound_hashes[i] = file_digest(bound_paths[i]);
    const std::string binary_hash = file_digest(argv[0]);
    std::ifstream input(records_path, std::ios::binary);
    require(next_line(input) == "PLANAR_CORE_RECORDS_V1", "record format version");
    auto sizes = parse_line(next_line(input));
    require(sizes.size() == 3 && sizes[0] > 0 && sizes[0] <= 1429
        && sizes[1] > 0 && sizes[1] <= 574317 && sizes[2] > 0, "invalid table sizes");
    const int nc = int(sizes[0]), np = int(sizes[1]);
    const Integer ns = sizes[2];
    require(ns < std::numeric_limits<unsigned>::max() && ns < 10000000, "shape stream too large");
    std::vector<Plane> cores, planes;
    std::set<Rows> core_rows, plane_rows;
    for (int i = 0; i < nc; ++i) {
        Rows rows = read_rows(input, 6);
        require(core_rows.insert(rows).second, "duplicate core table entry");
        cores.push_back(plane(rows));
    }
    for (int i = 0; i < np; ++i) {
        Rows rows = read_rows(input, 18);
        require(plane_rows.insert(rows).second, "duplicate plane table entry");
        planes.push_back(plane(rows));
    }
    Statistics statistics;
    // Independently enumerate all cores, including the paper-paid ones; direct
    // corner heights above do not read any primary core budgets or profiles.
    std::set<Rows> independently_unpaid;
    Rows prefix;
    std::function<void(int)> enumerate_core = [&](int maximum) {
        if (!prefix.empty()) {
            Plane p = plane(prefix);
            ++statistics.core_count;
            if (core_lower(p) >= 0) ++statistics.paid_core_count;
            else independently_unpaid.insert(prefix);
        }
        int row = int(prefix.size());
        for (int width = std::min(maximum, 7 - row); width >= 1; --width) {
            prefix.push_back(width); enumerate_core(width); prefix.pop_back();
        }
    };
    enumerate_core(7);
    require(core_rows == independently_unpaid, "primary unpaid-core table is incomplete or excessive");
    independent_planes(cores, planes, plane_rows, statistics);

    std::vector<Rows> core_transpose, plane_transpose;
    for (const Plane& p : cores) core_transpose.push_back(transpose(p.rows));
    for (const Plane& p : planes) plane_transpose.push_back(transpose(p.rows));
    std::array<unsigned, 32768> grid{};
    std::vector<Key> distinct;
    distinct.reserve(std::size_t(ns));
    Digest all_record_hash;
    std::array<Digest, 3> classified_hash;
    std::vector<Point> points, maxima;
    std::vector<int> boundaries;
    points.reserve(601); maxima.reserve(601); boundaries.reserve(601);
    for (Integer index = 0; index < ns; ++index) {
        std::string line = next_line(input);
        auto fields = parse_line(line);
        require(fields.size() == 13, "record does not have thirteen fields");
        Record r;
        std::copy(fields.begin(), fields.end(), r.begin());
        require(r[0] >= 0 && r[0] < nc, "bad core ID");
        for (int i = 1; i <= 3; ++i) require(r[i] >= 0 && r[i] < np, "bad plane ID");
        for (int i = 4; i <= 6; ++i) require(r[i] >= 1 && r[i] <= (i == 6 ? 24 : 26), "pure axis bound");
        require(r[7] >= 1 && r[7] <= 601 && r[12] >= 0 && r[12] <= 2, "modulus or class bound");
        const Plane& e = cores[r[0]];
        const Plane& xy = planes[r[1]];
        const Plane& xz = planes[r[2]];
        const Plane& yz = planes[r[3]];
        std::array<int, 3> plane_net;
        for (int family = 0; family < 3; ++family) {
            const auto& admissible = statistics.admissible_planes[r[0]][family];
            auto match = std::lower_bound(admissible.begin(), admissible.end(), std::array<int, 2>{int(r[family + 1]), -1000000});
            require(match != admissible.end() && (*match)[0] == r[family + 1], "record uses an inadmissible plane");
            plane_net[family] = (*match)[1];
        }
        require(e.rows.size() > 1 && e.rows.front() > 1, "single-axis core must use the previous theorem");
        require(e.rows <= core_transpose[r[0]], "core is not in the chosen S2 half-domain");
        if (e.rows == core_transpose[r[0]]) {
            require(xy.rows <= plane_transpose[r[1]], "xy is not in the chosen S2 half-domain");
            if (xy.rows == plane_transpose[r[1]]) {
                require(xz.rows <= yz.rows, "side planes are not in the chosen S2 half-domain");
                if (xz.rows == yz.rows) require(r[4] <= r[5], "axes are not in the chosen S2 half-domain");
            }
        }
        require(xy.degree <= 18 && xz.degree <= 16 && yz.degree <= 16, "uniform plane domain");
        points.clear(); maxima.clear(); boundaries.clear();
        const unsigned stamp = unsigned(index + 1);
        auto occupied = [&](int x, int y, int z) { return grid[x + 32 * y + 1024 * z] == stamp; };
        auto add = [&](int x, int y, int z) {
            require(x >= 0 && y >= 0 && z >= 0 && x <= 26 && y <= 26 && z <= 24, "point outside grid");
            int position = x + 32 * y + 1024 * z;
            require(grid[position] != stamp, "duplicate point while reconstructing B");
            grid[position] = stamp;
            points.push_back({x, y, z, x + y + z});
        };
        add(0, 0, 0);
        for (int n = 1; n <= r[4]; ++n) add(n, 0, 0);
        for (int n = 1; n <= r[5]; ++n) add(0, n, 0);
        for (int n = 1; n <= r[6]; ++n) add(0, 0, n);
        for (int y = 0; y < int(xy.rows.size()); ++y) for (int x = 0; x < xy.rows[y]; ++x) add(x + 1, y + 1, 0);
        for (int z = 0; z < int(xz.rows.size()); ++z) for (int x = 0; x < xz.rows[z]; ++x) add(x + 1, 0, z + 1);
        for (int z = 0; z < int(yz.rows.size()); ++z) for (int y = 0; y < yz.rows[z]; ++y) add(0, y + 1, z + 1);
        for (int y = 0; y < int(e.rows.size()); ++y) for (int x = 0; x < e.rows[y]; ++x) add(x + 1, y + 1, 1);
        int m = int(points.size());
        require(m == r[7], "point-count modulus mismatch");
        std::array<Integer, 3> sums{};
        Integer jax = 0, jprime = 0, boundary_sum = 0;
        int degree = 0;
        for (const Point& p : points) {
            require((p.x == 0 || occupied(p.x - 1, p.y, p.z))
                && (p.y == 0 || occupied(p.x, p.y - 1, p.z))
                && (p.z == 0 || occupied(p.x, p.y, p.z - 1)), "B is not down-closed");
            bool east = !occupied(p.x + 1, p.y, p.z);
            bool north = !occupied(p.x, p.y + 1, p.z);
            bool above = !occupied(p.x, p.y, p.z + 1);
            int boundary = east * (p.x + 1) + north * (p.y + 1) + above * (p.z + 1);
            boundaries.push_back(boundary);
            boundary_sum += boundary;
            if (east && north && above) maxima.push_back(p);
            sums[0] += p.x; sums[1] += p.y; sums[2] += p.z;
            jax += std::max((p.x > 0) + (p.y > 0) + (p.z > 0) - 1, 0);
            jprime += std::max(p.degree - 2, 0);
            degree = std::max(degree, p.degree);
        }
        require(boundary_sum == 3 * m, "boundary telescoping identity failed");
        std::sort(maxima.begin(), maxima.end(), [](const Point& a, const Point& b) { return a.degree > b.degree; });
        Integer capital = 0, pure_capital = 0;
        for (std::size_t i = 0; i < points.size(); ++i) {
            const Point& p = points[i];
            int height = -1;
            for (const Point& top : maxima) if (top.x >= p.x && top.y >= p.y && top.z >= p.z) {
                height = top.degree - p.degree; break;
            }
            require(height >= 0, "point has no dominating maximal point");
            Integer capacity = boundaries[i] * height;
            capital += capacity;
            if ((p.x > 0) + (p.y > 0) + (p.z > 0) == 1) pure_capital += capacity;
        }
        require(capital == r[8] && capital < jax, "direct C or negative budget mismatch");
        require(capital - jax == pure_capital + 2 * e.height_sum + e.boundary - 2 * e.size
            + plane_net[0] + plane_net[1] + plane_net[2], "direct B and independent planar decomposition disagree");
        require(jprime == r[9] && degree == r[11], "direct Jprime or degree mismatch");
        require(pure_capital <= -core_lower(e) - 1, "pure capacity exceeds the fixed-core paper bound");
        std::array<int, 3> mixed_max{std::max(xy.rows.front(), xz.rows.front()),
            std::max(int(xy.rows.size()), yz.rows.front()), std::max(int(xz.rows.size()), int(yz.rows.size()))};
        for (int axis = 0; axis < 3; ++axis) require(r[4 + axis] >= mixed_max[axis]
            && r[4 + axis] - mixed_max[axis] <= 7, "pure-axis tail domain mismatch");
        Integer product = r[4] * r[5] * r[6];
        Integer numerator = 3 * m * product - 4 * (sums[0] * r[5] * r[6]
            + sums[1] * r[4] * r[6] + sums[2] * r[4] * r[5]);
        require(numerator == r[10], "weight-box numerator mismatch");
        int classification = capital >= jprime ? 0 : numerator >= 0
            && numerator * degree * (m + 1) > Integer(m - 2) * m * product ? 1 : 2;
        require(classification == r[12], "independent payment classification mismatch");
        if (classification == 2) {
            std::sort(points.begin(), points.end(), [](const Point& a, const Point& b) {
                if (a.degree != b.degree) return a.degree < b.degree;
                return std::array<int, 3>{a.x, a.y, a.z} < std::array<int, 3>{b.x, b.y, b.z};
            });
            exclude_labels(points, sums, m, statistics, index);
        }
        Key key;
        for (int i = 0; i < 7; ++i) key[i] = int(r[i]);
        distinct.push_back(key);
        line += '\n';
        all_record_hash.add(line);
        classified_hash[classification].add(line);
        ++statistics.shape_count;
        ++statistics.classifications[classification];
        ++statistics.by_core[int(r[0])][classification];
        statistics.point_count += m;
        statistics.min_m = std::min(statistics.min_m, m);
        statistics.max_m = std::max(statistics.max_m, m);
        statistics.max_degree = std::max(statistics.max_degree, degree);
        statistics.max_coordinate = std::max(statistics.max_coordinate, int(std::max({r[4], r[5], r[6]})));
        if ((index & 4095) == 0) guard();
        if ((index + 1) % 131072 == 0) std::cerr << "Verified " << index + 1 << "/" << ns << ", CPU=" << cpu() << "\n";
    }
    std::string excess;
    require(!std::getline(input, excess) && input.eof(), "trailing data or input read failure");
    std::sort(distinct.begin(), distinct.end());
    require(std::adjacent_find(distinct.begin(), distinct.end()) == distinct.end(), "duplicate B descriptor");
    for (int i = 0; i < 6; ++i) require(file_digest(bound_paths[i]) == bound_hashes[i], "bound file changed during verification");
    guard();
    std::ostringstream result;
    result << std::setprecision(10)
        << "{\n  \"complete\":true,\n  \"verified\":true,\n  \"errors\":[],\n"
        << "  \"scope\":\"Every original B in the SHA-bound primary complete record stream; independent core and plane enumeration, direct maximal-point heights and boundary, exact payment, exhaustive first-moment labels. Three-dimensional domain exhaustion uses the separately audited primary source.\",\n"
        << "  \"records_sha256\":\"" << bound_hashes[0] << "\",\n"
        << "  \"primary_source_sha256\":\"" << bound_hashes[1] << "\",\n"
        << "  \"primary_label_source_sha256\":\"" << bound_hashes[2] << "\",\n"
        << "  \"primary_result_sha256\":\"" << bound_hashes[3] << "\",\n"
        << "  \"theory_sha256\":\"" << bound_hashes[4] << "\",\n"
        << "  \"independent_source_sha256\":\"" << bound_hashes[5] << "\",\n"
        << "  \"independent_binary_sha256\":\"" << binary_hash << "\",\n"
        << "  \"record_lines_sha256\":\"" << all_record_hash.finish() << "\",\n"
        << "  \"classification_sha256\":[";
    for (int i = 0; i < 3; ++i) { if (i) result << ','; result << '"' << classified_hash[i].finish() << '"'; }
    result << "],\n  \"core_table_size\":" << nc << ",\n  \"plane_table_size\":" << np
        << ",\n  \"all_nonempty_delta6_cores\":" << statistics.core_count
        << ",\n  \"paper_paid_cores\":" << statistics.paid_core_count
        << ",\n  \"envelope_degree\":" << statistics.envelope_degree
        << ",\n  \"envelope_boundary\":" << statistics.envelope_boundary
        << ",\n  \"all_nonempty_degree_envelope_planes\":" << statistics.all_envelope_degree_planes
        << ",\n  \"boundary_envelope_planes\":" << statistics.boundary_envelope_planes
        << ",\n  \"shape_count\":" << statistics.shape_count
        << ",\n  \"point_count\":" << statistics.point_count
        << ",\n  \"classifications\":[" << statistics.classifications[0] << ',' << statistics.classifications[1] << ',' << statistics.classifications[2]
        << "],\n  \"min_m\":" << statistics.min_m << ",\n  \"max_m\":" << statistics.max_m
        << ",\n  \"max_degree\":" << statistics.max_degree << ",\n  \"max_coordinate\":" << statistics.max_coordinate
        << ",\n  \"label_ordered_distinct_nonzero_pairs\":" << statistics.pairs
        << ",\n  \"first_moment_candidates\":" << statistics.moment_candidates
        << ",\n  \"candidates_with_nonunit_label\":" << statistics.nonunit_candidates
        << ",\n  \"label_point_checks\":" << statistics.collision_points
        << ",\n  \"feasible_labels\":" << statistics.feasible
        << ",\n  \"eliminated_axis_shape_counts\":[" << statistics.solved_axis[0] << ',' << statistics.solved_axis[1] << ',' << statistics.solved_axis[2]
        << "],\n  \"reduced_modulus_one_shapes\":" << statistics.reduced_modulus_one_shapes << ",\n  \"label_coefficient_gcd_shape_counts\":[";
    bool comma = false;
    for (auto [g, count] : statistics.label_gcd) { if (comma) result << ','; comma = true; result << '[' << g << ',' << count << ']'; }
    result << "],\n  \"per_core_classifications\":[";
    comma = false;
    for (auto [core, counts] : statistics.by_core) {
        if (comma) result << ','; comma = true;
        result << '[' << core << ',' << counts[0] << ',' << counts[1] << ',' << counts[2] << ']';
    }
    result << "],\n  \"admissible_planes_by_core\":[";
    for (int i = 0; i < nc; ++i) {
        if (i) result << ',';
        result << '[';
        for (int family = 0; family < 3; ++family) {
            if (family) result << ',';
            result << '[';
            const auto& list = statistics.admissible_planes[i][family];
            for (std::size_t j = 0; j < list.size(); ++j) {
                if (j) result << ',';
                result << '[' << list[j][0] << ',' << list[j][1] << ']';
            }
            result << ']';
        }
        result << ']';
    }
    rusage usage{};
    require(getrusage(RUSAGE_SELF, &usage) == 0, "cannot read resource usage");
    result << "],\n  \"peak_rss_mib\":" << double(usage.ru_maxrss) / (1024 * 1024)
        << ",\n  \"cpu_soft_seconds\":90,\n  \"cpu_hard_seconds\":91,\n  \"cpu_active_seconds\":89,\n"
        << "  \"body_cpu_seconds\":" << cpu() - start << ",\n  \"cpu_seconds\":" << cpu() << "\n}\n";
    std::string pending_path = output_path + ".pending";
    std::ofstream output(pending_path, std::ios::binary | std::ios::trunc);
    require(bool(output), "cannot open pending output");
    output << result.str(); output.close();
    require(bool(output), "cannot finish pending output");
    require(std::rename(pending_path.c_str(), output_path.c_str()) == 0, "cannot commit completed output");
    std::cout << "Complete: " << statistics.shape_count << " original B, " << statistics.classifications[2]
        << " label exclusions, " << statistics.moment_candidates << " first-moment candidates, CPU=" << cpu() << "\n";
    return 0;
} catch (const std::exception& error) {
    std::cerr << "INCOMPLETE: " << error.what() << "\n";
    return 1;
}

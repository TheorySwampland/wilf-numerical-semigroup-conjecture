// Independent verification of positive three-arm original-B certificates.
// Plane enumeration is independent. Three-dimensional domain exhaustion relies
// on the separately audited primary generator and the SHA-bound paper proof.
// Build: clang++ -std=c++20 -O3 -Wall -Wextra -pedantic -Wno-deprecated-declarations <source> -o <binary>
// Execute only after the research coordinator authorizes the first run.
#include <CommonCrypto/CommonDigest.h>
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <ctime>
#include <filesystem>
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
using Arms = std::array<int, 3>;
using Key = std::array<std::uint16_t, 7>;
using Record = std::array<Integer, 13>;
constexpr Integer expected_shapes = 4368626;
constexpr Integer expected_weighted = 12117013;
constexpr std::array<Integer, 4> expected_classes{0, 3914680, 453946, 0};
constexpr int absent = -1000000;

[[noreturn]] void fail(const std::string& message) { throw std::runtime_error(message); }
void require(bool condition, const char* message) { if (!condition) fail(message); }
double cpu() { return double(std::clock()) / CLOCKS_PER_SEC; }
void guard() { require(cpu() < 179.0, "active CPU guard: incomplete"); }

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
        for (unsigned char value : output) text << std::setw(2) << unsigned(value);
        return text.str();
    }
};

std::string file_digest(const std::filesystem::path& path) {
    std::ifstream input(path, std::ios::binary);
    if (!input) fail("cannot open hash input: " + path.string());
    Digest hash;
    std::array<char, 65536> buffer;
    while (input) {
        input.read(buffer.data(), buffer.size());
        hash.add(buffer.data(), std::size_t(input.gcount()));
    }
    require(input.eof(), "hash input read failure");
    return hash.finish();
}

std::vector<Integer> parse_line(const std::string& line) {
    std::vector<Integer> result;
    result.reserve(14);
    const char* current = line.data();
    const char* end = current + line.size();
    while (current != end) {
        if (!result.empty()) { require(*current == ' ', "noncanonical separator"); ++current; }
        require(current != end, "trailing separator");
        bool negative = *current == '-';
        if (negative) ++current;
        require(current != end && *current >= '0' && *current <= '9', "noninteger token");
        const char* first = current;
        Integer value = 0;
        while (current != end && *current >= '0' && *current <= '9') {
            require(value <= (std::numeric_limits<Integer>::max() - 9) / 10, "integer overflow");
            value = value * 10 + (*current++ - '0');
        }
        require(current - first == 1 || *first != '0', "leading zero");
        require(!negative || value != 0, "negative zero");
        result.push_back(negative ? -value : value);
    }
    return result;
}

std::string next_line(std::ifstream& input) {
    std::string line;
    require(bool(std::getline(input, line)), "unexpected end of record stream");
    return line;
}

Rows read_rows(std::ifstream& input) {
    auto values = parse_line(next_line(input));
    require(values.size() >= 2 && values[0] == Integer(values.size() - 1), "invalid row header");
    require(values[0] <= 13, "too many rows");
    Rows rows;
    for (std::size_t y = 1; y < values.size(); ++y) {
        require(values[y] >= 1 && values[y] + Integer(y) - 2 <= 12, "plane outside Delta12");
        require(y == 1 || values[y] <= values[y - 1], "rows are not nonincreasing");
        rows.push_back(int(values[y]));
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
    std::array<std::array<int, 13>, 13> height{};
    std::array<int, 2> sums{};
    int size = 0, degree = 0, boundary = 0;
};

// Heights use maximal corners and explicit domination, never successors.
Plane make_plane(const Rows& rows) {
    Plane p;
    p.rows = rows;
    std::array<std::array<int, 2>, 13> corners{};
    int count = 0;
    for (int y = 0; y < int(rows.size()); ++y)
        if (y + 1 == int(rows.size()) || rows[y + 1] < rows[y])
            corners[count++] = {rows[y] - 1, y};
    for (int y = 0; y < int(rows.size()); ++y) for (int x = 0; x < rows[y]; ++x) {
        int height = -1;
        for (int i = 0; i < count; ++i) if (corners[i][0] >= x && corners[i][1] >= y)
            height = std::max(height, corners[i][0] + corners[i][1] - x - y);
        require(height >= 0, "no dominating planar corner");
        p.height[y][x] = height;
        p.boundary += height * ((x + 2) * (x + 1 == rows[y])
            + (y + 2) * (y + 1 == int(rows.size()) || x >= rows[y + 1]));
        ++p.size;
        p.sums[0] += x + 1; p.sums[1] += y + 1;
        p.degree = std::max(p.degree, x + y);
    }
    return p;
}

// Sum capacities of the original positive planar points, adding a missing
// third successor exactly outside the forced cross. This does not use F-H+U.
int planar_net(const Plane& p, int a, int b) {
    int capacity = 0;
    for (int y = 0; y < int(p.rows.size()); ++y) for (int x = 0; x < p.rows[y]; ++x) {
        int boundary = (x + 2) * (x + 1 == p.rows[y])
            + (y + 2) * (y + 1 == int(p.rows.size()) || x >= p.rows[y + 1]);
        bool cross = (y == 0 && x <= a) || (x == 0 && y <= b);
        int height = p.height[y][x];
        if (cross) {
            // The origin's boundary is zero for two positive arms, so its
            // height is immaterial and no third-arm parameter is required.
            if (x == 0 && y == 0) require(boundary == 0, "positive-cross origin boundary");
            else height = std::max(height, y == 0 ? a + 1 - x : b + 1 - y);
        } else ++boundary;
        capacity += boundary * height;
    }
    return capacity - p.size;
}

int choose2(int n) { return n >= 2 ? n * (n - 1) / 2 : 0; }
int choose3(int n) { return n >= 3 ? n * (n - 1) * (n - 2) / 6 : 0; }
int axis_minimum(int v, int a) {
    return v - 1 <= a ? std::min(2 * a - 1, a + 1) : v - 1 + choose2(v - 1 - a);
}
using Matrix = std::array<std::array<int, 6>, 6>;
struct Core {
    Arms arms;
    int kappa, budget;
    std::vector<Arms> permutations;
};
struct PlaneDomain {
    Matrix loss{}, cap{}, count{};
    Integer all = 0, boundary_filtered = 0;
    std::vector<Matrix> net;
};

std::vector<Core> independent_cores(const std::vector<Arms>& supplied, PlaneDomain& domain) {
    for (auto& row : domain.cap) row.fill(absent);
    // Derive the paper's matrix from its seven small maximal-corner cases;
    // v=1 and v>=8 have nonnegative lower bounds by the paper proof.
    for (int a = 1; a <= 5; ++a) for (int b = 1; b <= 5; ++b) {
        int lower = 0;
        for (int v = 2; v <= 8; ++v)
            lower = std::min(lower, choose3(v - 2) + 5 - 5 * v + axis_minimum(v, a) + axis_minimum(v, b));
        domain.loss[a][b] = -lower;
    }
    std::vector<Core> answer;
    int all = 0, paid = 0;
    for (int a = 1; a <= 5; ++a) for (int b = a; b <= 5; ++b) for (int c = b; c <= 5; ++c) {
        int R = (a - 1) * (a - 1) + (b - 1) * (b - 1) + (c - 1) * (c - 1);
        if (R > 20) continue;
        ++all;
        require(a + b + c <= 10 && b + c <= 8, "paper core consequences fail");
        int kappa = 2 * R - 8;
        int budget = domain.loss[a][b] + domain.loss[a][c] + domain.loss[b][c] - kappa;
        if (budget <= 0) { ++paid; continue; }
        Core core{{a, b, c}, kappa, budget, {}};
        Arms permutation{0, 1, 2};
        do {
            Arms other{core.arms[permutation[0]], core.arms[permutation[1]], core.arms[permutation[2]]};
            if (other == core.arms) core.permutations.push_back(permutation);
        } while (std::next_permutation(permutation.begin(), permutation.end()));
        answer.push_back(core);
        for (int i = 0; i < 3; ++i) for (int j = 0; j < 3; ++j) if (i != j) {
            int x = core.arms[i], y = core.arms[j];
            domain.cap[x][y] = std::max(domain.cap[x][y], budget - domain.loss[x][y] - 1);
        }
    }
    require(all == 22 && paid == 6 && answer.size() == 16, "independent core count mismatch");
    require(answer.size() == supplied.size(), "supplied core size mismatch");
    for (std::size_t i = 0; i < answer.size(); ++i)
        require(answer[i].arms == supplied[i], "supplied core table differs from independent enumeration");
    return answer;
}

void independent_planes(const std::vector<Plane>& supplied, const std::map<Rows, int>& ids,
                        PlaneDomain& domain) {
    domain.net.resize(supplied.size());
    for (auto& matrix : domain.net) for (auto& row : matrix) row.fill(absent);
    std::set<Rows> retained;
    Rows prefix;
    std::function<void(int)> enumerate = [&](int ceiling) {
        if (!prefix.empty()) {
            ++domain.all;
            Plane p = make_plane(prefix);
            if (p.boundary <= 28) {
                ++domain.boundary_filtered;
                bool accepted = false;
                for (int a = 1; a <= 5 && a < prefix.front(); ++a)
                    for (int b = 1; b <= 5 && b < int(prefix.size()); ++b) {
                        if (domain.cap[a][b] == absent) continue;
                        int g = planar_net(p, a, b);
                        require(g >= -domain.loss[a][b], "planar loss lower bound fails");
                        require(p.boundary <= g + a + b + 5, "planar boundary lower bound fails");
                        if (g > domain.cap[a][b]) continue;
                        auto found = ids.find(prefix);
                        require(found != ids.end(), "supplied table omits an admissible plane");
                        require(domain.net[found->second][a][b] == absent, "duplicate pair-domain plane");
                        domain.net[found->second][a][b] = g;
                        ++domain.count[a][b];
                        accepted = true;
                    }
                if (accepted) require(retained.insert(prefix).second, "duplicate enumerated plane");
            }
            if ((domain.all & 16383) == 0) guard();
        }
        int y = int(prefix.size());
        for (int width = std::min(ceiling, 13 - y); width >= 1; --width) {
            prefix.push_back(width); enumerate(width); prefix.pop_back();
        }
    };
    enumerate(13);
    require(domain.all == 2674439, "Delta12 enumeration count differs");
    require(retained.size() == supplied.size() && retained.size() == 872, "retained plane union differs");
    for (const auto& p : supplied) require(retained.count(p.rows) == 1, "excess supplied plane");
    constexpr std::array<std::array<int, 3>, 9> primary_pair_counts{{
        {1, 1, 557}, {1, 2, 669}, {1, 3, 482}, {1, 4, 74}, {2, 2, 830},
        {2, 3, 616}, {2, 4, 101}, {3, 3, 409}, {3, 4, 39}
    }};
    for (auto entry : primary_pair_counts)
        require(domain.count[entry[0]][entry[1]] == entry[2] && domain.count[entry[1]][entry[0]] == entry[2],
            "primary pair-domain count differs");
    std::cerr << "Independent Delta12 plane domain complete: " << domain.all << ", retained="
              << retained.size() << ", CPU=" << cpu() << '\n';
}

struct Point {
    Arms coordinate;
    int degree;
};
struct Statistics {
    Integer shapes = 0, weighted = 0, point_count = 0;
    std::array<Integer, 4> classes{};
    std::array<Integer, 3> solved_axis{};
    Integer pairs = 0, candidates = 0, nonunit_candidates = 0, collision_points = 0;
    Integer reduced_one_shapes = 0, feasible = 0;
    int min_m = 335, max_m = 0, max_degree = 0, max_coordinate = 0;
    std::map<int, Integer> coefficient_gcd, by_m, stabilizer_order;
    std::array<std::array<Integer, 4>, 16> by_core{};
    std::array<Integer, 16> weighted_by_core{};
};

// Only the reduced moment coefficient is inverted. All original labels remain.
int inverse(int coefficient, int modulus) {
    int a = coefficient, b = modulus, x = 1, y = 0;
    while (b) {
        int quotient = a / b;
        int next = a - quotient * b; a = b; b = next;
        next = x - quotient * y; x = y; y = next;
    }
    require(a == 1, "reduced moment coefficient is not invertible");
    x %= modulus;
    return x < 0 ? x + modulus : x;
}

void exclude_labels(std::array<Point, 334>& points, int m, const std::array<Integer, 3>& sums,
                    Statistics& statistics, Integer record_index) {
    int eliminated = 0;
    for (int axis = 1; axis < 3; ++axis)
        if (std::gcd(int(sums[axis] % m), m) < std::gcd(int(sums[eliminated] % m), m)) eliminated = axis;
    int first = (eliminated + 1) % 3, second = (eliminated + 2) % 3;
    int coefficient = int(sums[eliminated] % m);
    int divisor = std::gcd(coefficient, m), reduced = m / divisor;
    ++statistics.solved_axis[eliminated];
    ++statistics.coefficient_gcd[divisor];
    statistics.reduced_one_shapes += reduced == 1;
    int reciprocal = reduced == 1 ? 0 : inverse(coefficient / divisor, reduced);
    std::array<int, 335> solution;
    solution.fill(-1);
    for (int rhs = 0; rhs < m; rhs += divisor)
        solution[rhs] = reduced == 1 ? 0 : ((rhs / divisor) * reciprocal) % reduced;
    std::array<bool, 335> nonunit{};
    for (int u = 1; u < m; ++u) nonunit[u] = std::gcd(u, m) != 1;
    std::sort(points.begin(), points.begin() + m, [](const Point& a, const Point& b) {
        return a.degree != b.degree ? a.degree < b.degree : a.coordinate < b.coordinate;
    });
    std::array<Arms, 334> label_points;
    for (int i = 0; i < m; ++i)
        label_points[i] = {points[i].coordinate[first], points[i].coordinate[second], points[i].coordinate[eliminated]};
    std::array<unsigned, 335> seen{};
    unsigned stamp = 0;
    int target = (m * (m - 1) / 2) % m;
    int a = int(sums[first] % m), b = int(sums[second] % m);
    // All u,v are visited, including equal labels and nonunits. For each pair,
    // all divisor solutions w=base+k*reduced are checked except forbidden w=0.
    // Each candidate is tested on the full original B in increasing degree.
    // There is no baseline pool, difference-set test, or unit normalization.
    for (int u = 1; u < m; ++u) {
        int rhs = (target - a * u) % m;
        if (rhs < 0) rhs += m;
        for (int v = 1; v < m; ++v) {
            rhs -= b;
            if (rhs < 0) rhs += m;
            ++statistics.pairs;
            int base = solution[rhs];
            if (base < 0) continue;
            for (int k = 0; k < divisor; ++k) {
                int w = base + k * reduced;
                if (w == 0) continue;
                ++statistics.candidates;
                statistics.nonunit_candidates += nonunit[u] || nonunit[v] || nonunit[w];
                if (++stamp == 0) { seen.fill(0); stamp = 1; }
                bool injective = true;
                for (int i = 0; i < m; ++i) {
                    const auto& p = label_points[i];
                    int residue = (p[0] * u + p[1] * v + p[2] * w) % m;
                    ++statistics.collision_points;
                    if (seen[residue] == stamp) { injective = false; break; }
                    seen[residue] = stamp;
                }
                if (injective) {
                    ++statistics.feasible;
                    Arms labels{};
                    labels[first] = u; labels[second] = v; labels[eliminated] = w;
                    fail("complete cyclic label found at record " + std::to_string(record_index)
                        + ": " + std::to_string(labels[0]) + "," + std::to_string(labels[1]) + "," + std::to_string(labels[2]));
                }
            }
        }
        if ((u & 15) == 0) guard();
    }
}

int plane_index(int i, int j) {
    constexpr int table[3][3]{{-1, 0, 1}, {0, -1, 2}, {1, 2, -1}};
    return table[i][j];
}

int main(int argc, char** argv) try {
    rlimit limit{180, 181};
    require(setrlimit(RLIMIT_CPU, &limit) == 0, "cannot install CPU limit");
    require(argc == 4, "usage: <binary> <records> <output-json> <source-directory>");
    const double started = cpu();
    const std::filesystem::path records_path = argv[1], output_path = argv[2], directory = argv[3];
    struct Binding { std::string name; std::filesystem::path path; std::string expected, actual; };
    std::vector<Binding> bindings{
        {"records", records_path, "915014e0e8c8ea50e7fe0172e612d181d8f76f542744692eabe006c608e06b73", ""},
        {"positive-branched-core.cpp", directory / "positive-branched-core.cpp", "a090ab2a181ca53b2a7507f87790259fce7931a97989c6092d586f1f8c73664b", ""},
        {"positive-branched-core.py", directory / "positive-branched-core.py", "de4b0327703c9b0ac82d07f0d98e8ac2fab0d40443cc5eeaff40035e9db3b269", ""},
        {"positive-branched-core-budget.md", directory / "positive-branched-core-budget.md", "38741ae336926c7dc1b55280f9622a0d124092557730d232dd0b84d679ee9179", ""},
        {"branched-core-budget.md", directory / "branched-core-budget.md", "c7f73c18ee2f9a994ad63b8d006578351348bb037021c5cd732311cf80c0e4ec", ""},
        {"carry-bound.md", directory / "carry-bound.md", "b1e185c2db3ce16c204e5b12f42914319e4c9361a46cd83866fe80e6f6206ca1", ""},
        {"axis-carry-bound.md", directory / "axis-carry-bound.md", "1f2b52cce7cbcb936256a2003925ac0d7780df85c922e761e9102401b1a97a80", ""},
        {"planar-core.md", directory / "planar-core.md", "343d038e7b72d4e676bfd033303ee0374302d5eace04f6d924e0ed67ce8ebc0c", ""},
        {"positive-branched-core.json", directory / "positive-branched-core.json", "4fb50dc2e57b6d0ba64fa2a9b44f8291880b9647ab693b7ad6ce9b1a8e833d0d", ""},
        {"positive-branched-core-independent.cpp", directory / "positive-branched-core-independent.cpp", "", ""}
    };
    for (auto& binding : bindings) {
        binding.actual = file_digest(binding.path);
        if (!binding.expected.empty() && binding.actual != binding.expected) fail("frozen input hash differs: " + binding.name);
    }
    const std::string binary_hash = file_digest(argv[0]);
    require(std::filesystem::file_size(records_path) == 165520579, "record stream size differs");
    std::ifstream input(records_path, std::ios::binary);
    require(next_line(input) == "BRANCHED_CORE_RECORDS_V1", "record format version differs");
    auto sizes = parse_line(next_line(input));
    require(sizes.size() == 2 && sizes[0] == 16 && sizes[1] == 872, "table sizes differ");
    std::vector<Arms> supplied_cores;
    for (int i = 0; i < sizes[0]; ++i) {
        auto row = parse_line(next_line(input));
        require(row.size() == 3 && row[0] >= 1 && row[0] <= row[1] && row[1] <= row[2] && row[2] <= 5, "invalid sorted core");
        supplied_cores.push_back({int(row[0]), int(row[1]), int(row[2])});
    }
    std::vector<Plane> planes;
    std::map<Rows, int> ids;
    for (int i = 0; i < sizes[1]; ++i) {
        Rows rows = read_rows(input);
        require(ids.emplace(rows, i).second, "duplicate supplied plane");
        require(planes.empty() || planes.back().rows < rows, "plane IDs do not follow row lexicographic order");
        planes.push_back(make_plane(rows));
    }
    PlaneDomain domain;
    auto cores = independent_cores(supplied_cores, domain);
    independent_planes(planes, ids, domain);
    std::vector<int> transpose_id;
    for (const auto& p : planes) {
        auto found = ids.find(transpose(p.rows));
        require(found != ids.end(), "plane union is not closed under transpose");
        transpose_id.push_back(found->second);
    }
    Statistics statistics;
    std::array<unsigned, 32768> grid{};
    std::array<Point, 334> points, maxima;
    std::array<int, 334> boundaries;
    std::vector<Key> distinct;
    distinct.reserve(std::size_t(expected_shapes));
    Digest record_digest;
    std::array<Digest, 4> class_digest;
    for (Integer index = 0; index < expected_shapes; ++index) {
        std::string line = next_line(input);
        auto fields = parse_line(line);
        require(fields.size() == 13, "record does not have thirteen fields");
        Record r;
        std::copy(fields.begin(), fields.end(), r.begin());
        require(r[0] >= 0 && r[0] < 16, "invalid core ID");
        for (int i = 1; i <= 3; ++i) require(r[i] >= 0 && r[i] < 872, "invalid plane ID");
        for (int i = 4; i <= 6; ++i) require(r[i] >= 1 && r[i] <= 18, "invalid pure axis length");
        require(r[7] >= 1 && r[7] <= 334 && r[12] >= 0 && r[12] <= 3, "invalid modulus or class");
        const Core& core = cores[r[0]];
        Arms axes{int(r[4]), int(r[5]), int(r[6])};
        std::array<int, 3> net{}, mixed_max{};
        for (int i = 0; i < 3; ++i) for (int j = i + 1; j < 3; ++j) {
            int family = plane_index(i, j), id = int(r[family + 1]);
            int a = core.arms[i], b = core.arms[j];
            int value = domain.net[id][a][b];
            require(value != absent && value <= core.budget - domain.loss[a][b] - 1, "record plane outside exact core domain");
            require(planes[id].boundary <= value + a + b + 5, "record plane boundary domain");
            net[family] = value;
            mixed_max[i] = std::max(mixed_max[i], planes[id].rows.front());
            mixed_max[j] = std::max(mixed_max[j], int(planes[id].rows.size()));
        }
        int delta_sum = 0;
        for (int i = 0; i < 3; ++i) {
            int delta = axes[i] - mixed_max[i];
            require(delta >= 0 && delta <= 5, "record axis outside complete tail domain");
            delta_sum += delta;
        }
        require(delta_sum <= 10, "record axis tail sum exceeds paper bound");
        unsigned stamp = unsigned(index + 1);
        int count = 0, maximal_count = 0;
        auto occupied = [&](int x, int y, int z) { return grid[x + 32 * y + 1024 * z] == stamp; };
        auto add = [&](int x, int y, int z) {
            require(count < 334 && x >= 0 && y >= 0 && z >= 0 && x <= 18 && y <= 18 && z <= 18, "point outside storage domain");
            int position = x + 32 * y + 1024 * z;
            require(grid[position] != stamp, "duplicate reconstructed point");
            grid[position] = stamp;
            points[count++] = {{x, y, z}, x + y + z};
        };
        add(0, 0, 0);
        for (int i = 0; i < 3; ++i) for (int t = 1; t <= axes[i]; ++t) {
            Arms p{}; p[i] = t; add(p[0], p[1], p[2]);
        }
        for (int i = 0; i < 3; ++i) for (int j = i + 1; j < 3; ++j) {
            const auto& p = planes[r[plane_index(i, j) + 1]];
            for (int y = 0; y < int(p.rows.size()); ++y) for (int x = 0; x < p.rows[y]; ++x) {
                Arms point{}; point[i] = x + 1; point[j] = y + 1;
                add(point[0], point[1], point[2]);
            }
        }
        add(1, 1, 1);
        for (int i = 0; i < 3; ++i) for (int t = 1; t <= core.arms[i]; ++t) {
            Arms point{1, 1, 1}; point[i] += t; add(point[0], point[1], point[2]);
        }
        int m = count;
        require(m == r[7], "direct point count differs from modulus");
        std::array<Integer, 3> sums{}, boundary_moments{};
        Integer jax = 0, jprime = 0, boundary_sum = 0;
        int degree = 0;
        for (int i = 0; i < m; ++i) {
            auto [x, y, z] = points[i].coordinate;
            require((x == 0 || occupied(x - 1, y, z)) && (y == 0 || occupied(x, y - 1, z))
                && (z == 0 || occupied(x, y, z - 1)), "reconstructed B is not down-closed");
            bool east = !occupied(x + 1, y, z), north = !occupied(x, y + 1, z), above = !occupied(x, y, z + 1);
            int boundary = east * (x + 1) + north * (y + 1) + above * (z + 1);
            boundaries[i] = boundary;
            boundary_sum += boundary;
            if (east && north && above) maxima[maximal_count++] = points[i];
            for (int axis = 0; axis < 3; ++axis) {
                sums[axis] += points[i].coordinate[axis];
                boundary_moments[axis] += boundary * points[i].coordinate[axis];
            }
            jax += std::max((x > 0) + (y > 0) + (z > 0) - 1, 0);
            jprime += std::max(points[i].degree - 2, 0);
            degree = std::max(degree, points[i].degree);
        }
        require(boundary_sum == 3 * m, "boundary count telescoping identity");
        for (int axis = 0; axis < 3; ++axis)
            require(boundary_moments[axis] == 4 * sums[axis], "boundary coordinate telescoping identity");
        // Jax and the three sums are not explicit stream fields. Check their
        // support-partition formulas as well as the direct pointwise values.
        int core_size = 1 + std::accumulate(core.arms.begin(), core.arms.end(), 0);
        Integer partition_jax = 2 * core_size;
        std::array<Integer, 3> partition_sums{};
        for (int i = 0; i < 3; ++i)
            partition_sums[i] = core_size + core.arms[i] * (core.arms[i] + 1) / 2 + axes[i] * (axes[i] + 1) / 2;
        for (int i = 0; i < 3; ++i) for (int j = i + 1; j < 3; ++j) {
            const auto& p = planes[r[plane_index(i, j) + 1]];
            partition_jax += p.size;
            partition_sums[i] += p.sums[0]; partition_sums[j] += p.sums[1];
        }
        require(jax == partition_jax && sums == partition_sums, "direct Jax or coordinate sum differs from support partition");
        std::sort(maxima.begin(), maxima.begin() + maximal_count,
            [](const Point& a, const Point& b) { return a.degree > b.degree; });
        Integer capital = 0, pure_capital = 0;
        for (int i = 0; i < m; ++i) {
            const auto& p = points[i];
            int height = -1;
            for (int j = 0; j < maximal_count; ++j) {
                const auto& top = maxima[j];
                if (top.coordinate[0] >= p.coordinate[0] && top.coordinate[1] >= p.coordinate[1]
                    && top.coordinate[2] >= p.coordinate[2]) { height = top.degree - p.degree; break; }
            }
            require(height >= 0, "point has no dominating maximal point");
            Integer capacity = boundaries[i] * height;
            capital += capacity;
            if ((p.coordinate[0] > 0) + (p.coordinate[1] > 0) + (p.coordinate[2] > 0) == 1) pure_capital += capacity;
        }
        require(capital == r[8] && capital < jax, "direct C or negative-budget mismatch");
        require(capital - jax == pure_capital + core.kappa + net[0] + net[1] + net[2], "direct B differs from independent planar decomposition");
        require(pure_capital <= core.budget - 1, "pure capacity exceeds exact core budget");
        require(jprime == r[9] && degree == r[11], "direct Jprime or degree mismatch");
        Integer product = Integer(axes[0]) * axes[1] * axes[2];
        Integer numerator = 3 * m * product - 4 * (sums[0] * axes[1] * axes[2]
            + sums[1] * axes[0] * axes[2] + sums[2] * axes[0] * axes[1]);
        require(numerator == r[10], "direct weight-box numerator mismatch");
        int classification = capital >= jprime ? 0 : numerator >= 0
            && numerator * degree * (m + 1) > Integer(m - 2) * m * product ? 1 : 2;
        require(classification == r[12], "independent payment class mismatch");
        Key key;
        for (int i = 0; i < 7; ++i) key[i] = std::uint16_t(r[i]);
        int fixed = 0;
        for (const auto& permutation : core.permutations) {
            Key transformed = key;
            for (int i = 0; i < 3; ++i) {
                transformed[4 + i] = std::uint16_t(axes[permutation[i]]);
                for (int j = i + 1; j < 3; ++j) {
                    int source = int(r[plane_index(permutation[i], permutation[j]) + 1]);
                    transformed[plane_index(i, j) + 1] = std::uint16_t(permutation[i] < permutation[j] ? source : transpose_id[source]);
                }
            }
            require(!(transformed < key), "record is not the chosen full-S3 orbit representative");
            bool point_fixed = true;
            // The identity fixes the reconstructed set by definition. Every
            // other possible stabilizer is checked directly on all its points.
            if (permutation != Arms{0, 1, 2}) for (int i = 0; i < m; ++i) {
                const auto& p = points[i].coordinate;
                if (!occupied(p[permutation[0]], p[permutation[1]], p[permutation[2]])) { point_fixed = false; break; }
            }
            require(point_fixed == (transformed == key), "descriptor and actual-point stabilizers differ");
            fixed += point_fixed;
        }
        require(fixed > 0 && int(core.permutations.size()) % fixed == 0, "invalid orbit stabilizer");
        int weight = int(core.permutations.size()) / fixed;
        statistics.weighted += weight;
        statistics.weighted_by_core[r[0]] += weight;
        ++statistics.stabilizer_order[fixed];
        if (classification == 2) exclude_labels(points, m, sums, statistics, index);
        distinct.push_back(key);
        line += '\n'; record_digest.add(line); class_digest[classification].add(line);
        ++statistics.shapes; ++statistics.classes[classification]; ++statistics.by_core[r[0]][classification];
        ++statistics.by_m[m]; statistics.point_count += m;
        statistics.min_m = std::min(statistics.min_m, m); statistics.max_m = std::max(statistics.max_m, m);
        statistics.max_degree = std::max(statistics.max_degree, degree);
        statistics.max_coordinate = std::max(statistics.max_coordinate, *std::max_element(axes.begin(), axes.end()));
        if ((index & 4095) == 0) guard();
        if ((index + 1) % 131072 == 0)
            std::cerr << "Verified " << index + 1 << '/' << expected_shapes << ", candidates=" << statistics.candidates << ", CPU=" << cpu() << '\n';
    }
    std::string extra;
    require(!std::getline(input, extra) && input.eof(), "trailing record or read failure");
    std::sort(distinct.begin(), distinct.end());
    require(std::adjacent_find(distinct.begin(), distinct.end()) == distinct.end(), "duplicate shape descriptor");
    require(statistics.shapes == expected_shapes && statistics.weighted == expected_weighted
        && statistics.classes == expected_classes, "primary summary counts differ");
    require(statistics.min_m == 26 && statistics.max_m == 104, "primary modulus range differs");
    for (const auto& binding : bindings)
        if (file_digest(binding.path) != binding.actual) fail("bound input changed during verification: " + binding.name);
    guard();
    std::ostringstream result;
    result << std::setprecision(12)
        << "{\n  \"complete\":true,\n  \"verified\":true,\n  \"errors\":[],\n"
        << "  \"scope\":\"Independent complete Delta12 plane enumeration and verification of every original B in the frozen primary record stream, including direct maximal-point heights, boundary, payment, S3 orbit/stabilizer, and all nonzero first-moment labels. Three-dimensional domain exhaustion uses the separately audited primary source and paper.\",\n"
        << "  \"input_sha256\":{";
    for (std::size_t i = 0; i < bindings.size(); ++i) {
        if (i) result << ',';
        result << '\n' << "    \"" << bindings[i].name << "\":\"" << bindings[i].actual << '\"';
    }
    result << "\n  },\n  \"independent_binary_sha256\":\"" << binary_hash
        << "\",\n  \"record_lines_sha256\":\"" << record_digest.finish() << "\",\n  \"classification_sha256\":[";
    for (int i = 0; i < 4; ++i) { if (i) result << ','; result << '\"' << class_digest[i].finish() << '\"'; }
    result << "],\n  \"all_nonempty_delta12_planes\":" << domain.all
        << ",\n  \"boundary_at_most_28_planes\":" << domain.boundary_filtered
        << ",\n  \"retained_plane_union\":" << planes.size()
        << ",\n  \"admissible_cores\":22,\n  \"paper_paid_cores\":6,\n  \"retained_cores\":16,\n  \"pair_domain\":[";
    bool comma = false;
    for (int a = 1; a <= 5; ++a) for (int b = 1; b <= 5; ++b) if (domain.cap[a][b] != absent) {
        if (comma) result << ','; comma = true;
        result << '[' << a << ',' << b << ',' << domain.loss[a][b] << ',' << domain.cap[a][b] << ',' << domain.count[a][b] << ']';
    }
    result << "],\n  \"plane_domain_record_format\":\"[plane_id,a,b,g,A]\",\n  \"plane_domain_records\":[";
    comma = false;
    for (int id = 0; id < int(planes.size()); ++id)
        for (int a = 1; a <= 5; ++a) for (int b = 1; b <= 5; ++b) if (domain.net[id][a][b] != absent) {
            if (comma) result << ','; comma = true;
            result << '[' << id << ',' << a << ',' << b << ',' << domain.net[id][a][b] << ',' << planes[id].boundary << ']';
        }
    result << "],\n  \"shape_count\":" << statistics.shapes
        << ",\n  \"weighted_shapes_with_sorted_arms\":" << statistics.weighted
        << ",\n  \"class_counts\":[";
    for (int i = 0; i < 4; ++i) { if (i) result << ','; result << statistics.classes[i]; }
    result << "],\n  \"point_count\":" << statistics.point_count
        << ",\n  \"min_m\":" << statistics.min_m << ",\n  \"max_m\":" << statistics.max_m
        << ",\n  \"max_degree\":" << statistics.max_degree << ",\n  \"max_coordinate\":" << statistics.max_coordinate
        << ",\n  \"label_nonzero_pairs\":" << statistics.pairs
        << ",\n  \"first_moment_candidates\":" << statistics.candidates
        << ",\n  \"candidates_with_nonunit_label\":" << statistics.nonunit_candidates
        << ",\n  \"label_point_checks\":" << statistics.collision_points
        << ",\n  \"feasible_labels\":" << statistics.feasible
        << ",\n  \"eliminated_axis_shape_counts\":[" << statistics.solved_axis[0] << ',' << statistics.solved_axis[1] << ',' << statistics.solved_axis[2]
        << "],\n  \"reduced_modulus_one_shapes\":" << statistics.reduced_one_shapes;
    auto emit_map = [&](const char* name, const std::map<int, Integer>& values) {
        result << ",\n  \"" << name << "\":[";
        bool separator = false;
        for (auto [key, count] : values) { if (separator) result << ','; separator = true; result << '[' << key << ',' << count << ']'; }
        result << ']';
    };
    emit_map("coefficient_gcd_shape_counts", statistics.coefficient_gcd);
    emit_map("by_m", statistics.by_m);
    emit_map("stabilizer_order_counts", statistics.stabilizer_order);
    result << ",\n  \"per_core_classification_and_weight\":[";
    for (int i = 0; i < 16; ++i) {
        if (i) result << ',';
        result << '[' << i;
        for (auto count : statistics.by_core[i]) result << ',' << count;
        result << ',' << statistics.weighted_by_core[i] << ']';
    }
    rusage usage{};
    require(getrusage(RUSAGE_SELF, &usage) == 0, "cannot read resource usage");
    // This certificate targets macOS, where ru_maxrss is measured in bytes.
    result << "],\n  \"peak_rss_mib\":" << double(usage.ru_maxrss) / (1024 * 1024)
        << ",\n  \"cpu_soft_seconds\":180,\n  \"cpu_hard_seconds\":181,\n  \"cpu_active_seconds\":179,\n"
        << "  \"body_cpu_seconds\":" << cpu() - started << ",\n  \"cpu_seconds\":" << cpu() << "\n}\n";
    auto pending = output_path;
    pending += ".pending";
    guard();
    std::ofstream output(pending, std::ios::binary | std::ios::trunc);
    require(bool(output), "cannot open pending output");
    output << result.str(); output.close();
    require(bool(output), "cannot finish pending output");
    guard();
    require(std::rename(pending.c_str(), output_path.c_str()) == 0, "cannot commit completed output");
    std::cout << "Complete: " << statistics.shapes << " original B, " << statistics.classes[2]
              << " label exclusions, " << statistics.candidates << " moment candidates, CPU=" << cpu() << '\n';
    return 0;
} catch (const std::exception& error) {
    std::cerr << "INCOMPLETE: " << error.what() << '\n';
    return 1;
}

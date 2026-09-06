// Complete nonzero cyclic-label check; proof interface: planar-core.md.
#include <algorithm>
#include <array>
#include <ctime>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <sys/resource.h>
#include <tuple>
#include <vector>

using Mask = unsigned __int128;
using Point = std::array<int,3>;
using Shape = std::array<int,12>;
struct Label { int u,v,w; Mask occupied; };
double cpu() { return double(std::clock())/CLOCKS_PER_SEC; }
Mask rotate(Mask bits, int shift, int m, Mask full) {
    shift %= m;
    return shift ? ((bits << shift) | (bits >> (m-shift))) & full : bits;
}

int main(int argc, char** argv) {
    if (argc != 3) return 1;
    rlimit limit{45,46};
    if (setrlimit(RLIMIT_CPU,&limit)) return 2;
    const double start = cpu();
    std::ifstream in(argv[1]);
    int nc,np,ns;
    in >> nc >> np >> ns;
    std::vector<std::vector<int>> cores(nc), planes(np);
    for (auto* family : {&cores,&planes}) for (auto& rows : *family) {
        int n; in >> n; rows.resize(n); for(int& w:rows) in >> w;
    }
    std::vector<Shape> shapes(ns);
    std::map<std::pair<int,int>,std::vector<int>> groups;
    for(int k=0;k<ns;++k) {
        for(int& value:shapes[k]) in >> value;
        groups[{shapes[k][0],shapes[k][7]}].push_back(k);
    }
    if (!in) return 3;
    long long ordered_pairs=0, base_pair_pass=0, pool_total=0, moment_pass=0, full_tests=0;
    long long empty_pool_shapes=0, rejected_shapes=0, feasible_shapes=0;
    std::vector<std::array<int,4>> witnesses;
    std::vector<std::array<long long,5>> group_records;
    for(const auto& [key,indices]:groups) {
        const auto& erows=cores[key.first];
        int m=key.second;
        if(m>=127) return 4;
        Mask full=(Mask(1)<<m)-1;
        std::vector<Point> a;
        std::set<Point> baseline;
        std::vector<int> arows{erows[0]+1};
        for(int width:erows) arows.push_back(width+1);
        for(int y=0;y<int(arows.size());++y) for(int x=0;x<arows[y];++x) {
            a.push_back({x,y,0}); baseline.insert({x,y,0}); baseline.insert({x,y,1});
        }
        std::vector<Label> pool;
        for(int u=1;u<m;++u) for(int v=1;v<m;++v) {
            ++ordered_pairs;
            Mask abits=0;
            std::vector<int> residues;
            bool injective=true;
            for(const auto& point:a) {
                int r=(point[0]*u+point[1]*v)%m;
                Mask bit=Mask(1)<<r;
                if(abits&bit) { injective=false; break; }
                abits|=bit; residues.push_back(r);
            }
            if(!injective) continue;
            ++base_pair_pass;
            Mask forbidden=0;
            for(int r:residues) forbidden |= rotate(abits,(m-r)%m,m,full);
            Mask allowed=full^forbidden;
            for(int w=1;w<m;++w) if(allowed&(Mask(1)<<w))
                pool.push_back({u,v,w,abits|rotate(abits,w,m,full)});
        }
        pool_total += pool.size();
        long long local_feasible=0;
        if(pool.empty()) empty_pool_shapes+=indices.size();
        for(int index:indices) {
            if(pool.empty()) { ++rejected_shapes; continue; }
            const Shape& sh=shapes[index];
            std::set<Point> points{{0,0,0}};
            for(int axis=0;axis<3;++axis) for(int n=1;n<=sh[4+axis];++n) {
                Point p{0,0,0}; p[axis]=n; points.insert(p);
            }
            for(int k=0;k<3;++k) {
                int first=(k==2?1:0), second=(k==0?1:2);
                const auto& rows=planes[sh[1+k]];
                for(int y=0;y<int(rows.size());++y) for(int x=0;x<rows[y];++x) {
                    Point p{0,0,0}; p[first]=x+1;p[second]=y+1;points.insert(p);
                }
            }
            for(int y=0;y<int(erows.size());++y) for(int x=0;x<erows[y];++x)
                points.insert({x+1,y+1,1});
            if(int(points.size())!=m) return 5;
            std::vector<Point> extra;
            Point sums{0,0,0};
            for(const auto& p:points) {
                for(int i=0;i<3;++i) sums[i]+=p[i];
                if(!baseline.contains(p)) extra.push_back(p);
            }
            if(extra.size()+baseline.size()!=points.size()) return 6;
            bool feasible=false;
            for(const auto& label:pool) {
                if((sums[0]*label.u+sums[1]*label.v+sums[2]*label.w-m*(m-1)/2)%m) continue;
                ++moment_pass; ++full_tests;
                Mask occupied=label.occupied;
                bool injective=true;
                for(const auto& p:extra) {
                    int r=(p[0]*label.u+p[1]*label.v+p[2]*label.w)%m;
                    Mask bit=Mask(1)<<r;
                    if(occupied&bit) { injective=false; break; }
                    occupied|=bit;
                }
                if(injective) {
                    if(occupied!=full) return 7;
                    witnesses.push_back({index,label.u,label.v,label.w});
                    feasible=true; break;
                }
            }
            if(feasible) { ++local_feasible; ++feasible_shapes; }
            else ++rejected_shapes;
            if((full_tests&4095)==0 && cpu()>=44) {
                std::cerr << "Active CPU guard: incomplete, no result.\n"; return 8;
            }
        }
        group_records.push_back({key.first,m,(long long)indices.size(),(long long)pool.size(),local_feasible});
        if(cpu()>=44) { std::cerr << "Active CPU guard: incomplete, no result.\n"; return 8; }
    }
    if(feasible_shapes) {
        std::cerr << "Unpaid cyclic-label shape found; no complete certificate.\n";
        return 9;
    }
    std::ofstream out(argv[2]);
    if(!out) return 10;
    out << std::setprecision(9);
    out << "{\"complete\":true,\"shape_count\":" << ns << ",\"group_count\":" << groups.size()
        << ",\"ordered_nonzero_pairs\":" << ordered_pairs << ",\"base_pair_pass\":" << base_pair_pass
        << ",\"baseline_label_pool_size\":" << pool_total << ",\"first_moment_pass\":" << moment_pass
        << ",\"empty_pool_shapes\":" << empty_pool_shapes << ",\"rejected_shapes\":" << rejected_shapes
        << ",\"feasible_shapes\":" << feasible_shapes
        << ",\"cpu_soft_seconds\":45,\"cpu_hard_seconds\":46,\"cpu_active_seconds\":44,\"body_cpu_seconds\":" << cpu()-start
        << ",\"cpu_seconds\":" << cpu() << ",\"witnesses\":[";
    for(size_t i=0;i<witnesses.size();++i) {
        if(i) out << ',';
        const auto& w=witnesses[i];out << '[' << w[0] << ',' << w[1] << ',' << w[2] << ',' << w[3] << ']';
    }
    out << "],\"groups\":[";
    for(size_t i=0;i<group_records.size();++i) {
        if(i) out << ',';
        out << '[';
        for(int j=0;j<5;++j) { if(j) out << ',';out << group_records[i][j]; }
        out << ']';
    }
    out << "]}\n";
    out.flush();
    if(!out) return 10;
    std::cout << "Complete: shapes=" << ns << ", rejected=" << rejected_shapes << ", feasible=" << feasible_shapes
              << ", groups=" << groups.size() << ", pools=" << pool_total << ", CPU=" << cpu() << '\n';
}

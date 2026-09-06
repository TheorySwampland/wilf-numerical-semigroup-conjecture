// Complete paper-domain enumeration; see positive-branched-core-budget.md.
// Shape coordinates are quotiented only by simultaneous permutations of all axes.
#include <algorithm>
#include <array>
#include <cassert>
#include <ctime>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <tuple>
#include <sys/resource.h>
#include <vector>
using namespace std;
using Mask=unsigned __int128;
using Point=array<int,3>;
const int BB[6][6]={{0},{0,7,8,8,7,6},{0,8,9,10,9,8},{0,8,10,11,10,9},
                   {0,7,9,10,11,10},{0,6,8,9,10,9}};
struct Plane {
    vector<int> row;
    int id=-1,g,n,L,p[2],sum[2]{},up[2][14]{},suffix[2][14]{};
    unsigned long long code[2]{};
};
struct Core { array<int,3>a;int k; };
vector<Core> cores;
vector<Plane> profile[6][6];
int cap[6][6],boundary_limit=0;
vector<int> row;
long long allplanes=0, budget_skeleton=0, exact_skeleton=0, negative_geometry=0;
map<int,long long> by_m;
long long raw_geometry=0, classifications[4]{},normalized_pairs=0,pair_pass=0;
long long pool_total=0,moment_pass=0,full_point_checks=0,empty_pool_shapes=0;
long long canonical_skeletons=0;
struct Label { int u,v,w;Mask occupied; };
struct Pool { vector<Label> labels;long long shapes=0,rejected=0,feasible=0; };
map<pair<int,int>,Pool> pools;
vector<array<int,5>> witnesses;
double cpu() {return double(clock())/CLOCKS_PER_SEC;}
void guard() {
    if(cpu()>119) {
        cerr<<"CPU guard: incomplete; no completion result\n";exit(2);
    }
}
void visit() {
    ++allplanes;
    const int Y=int(row.size())-1,X=row[0]-1;
    int h[13][13],A=0,H=0,N=0,L=0;
    for(int y=Y;y>=0;--y)for(int x=row[y]-1;x>=0;--x) {
        bool east=x+1<row[y],north=y<Y && x<row[y+1];
        int hh=1+max(east?h[y][x+1]:-1,north?h[y+1][x]:-1);
        h[y][x]=hh;H+=hh;N++;L=max(L,x+y);
        A+=((x+2)*!east+(y+2)*!north)*hh;
    }
    if(A>boundary_limit)return;
    int F=H+A-N;
    for(int a=1;a<=min(5,X);++a)for(int b=1;b<=min(5,Y);++b) {
        if(cap[a][b]<-99)continue;
        int g=F-h[0][0];
        for(int x=1;x<=a;++x) {
            g-=h[0][x];
            g+=((x+2)*(x==X)+2*(x>=row[1]))*max(0,a+1-x-h[0][x]);
        }
        for(int y=1;y<=b;++y) {
            g-=h[y][0];
            g+=(2*(row[y]==1)+(y+2)*(y==Y))*max(0,b+1-y-h[y][0]);
        }
        if(g>cap[a][b])continue;
        assert(g>=-BB[a][b]);assert(A<=g+a+b+5);
        Plane p{};p.row=row;p.g=g;p.n=N;p.L=L;p.p[0]=X+1;p.p[1]=Y+1;
        for(int y=0;y<=Y;++y) {
            p.code[0]|=static_cast<unsigned long long>(row[y])<<(4*(12-y));
            p.sum[0]+=row[y]*(row[y]+1)/2;p.sum[1]+=(y+1)*row[y];
        }
        for(int x=0;x<=X;++x) {
            int height=0;for(int width:row)height+=width>x;
            p.code[1]|=static_cast<unsigned long long>(height)<<(4*(12-x));
        }
        for(int t=X+1;t>=1;--t) {
            p.up[0][t]=t+1+h[0][t-1];
            p.suffix[0][t-1]=p.suffix[0][t]+1+h[0][t-1];
        }
        for(int t=Y+1;t>=1;--t) {
            p.up[1][t]=t+1+h[t-1][0];
            p.suffix[1][t-1]=p.suffix[1][t]+1+h[t-1][0];
        }
        profile[a][b].push_back(p);
    }
}
void generate(int bound) {
    if(!row.empty())visit();
    int y=int(row.size());
    for(int width=1;width<=min(bound,13-y);++width) {
        row.push_back(width);generate(width);row.pop_back();
    }
}
int minimal(const Plane& P,int u,const Plane& Q,int v) {
    int p=P.p[u],q=Q.p[v];
    return p>q?P.suffix[u][q]:Q.suffix[v][p];
}
array<int,6> capacities(const Plane&P,int u,const Plane&Q,int v,int arm,int T) {
    int p=max(P.p[u],Q.p[v]);array<int,6> answer{};
    for(int delta=0;delta<=5;++delta) {
        int n=p+delta,total=0;
        for(int t=1;t<=n;++t) {
            int up=0;
            if(t<=P.p[u])up=max(up,P.up[u][t]);
            if(t<=Q.p[v])up=max(up,Q.up[v][t]);
            if(t==1)up=max(up,T+3);
            else if(t<=arm+1)up=max(up,arm+3);
            int boundary=(t==n)*(t+1)+(t>P.p[u])+(t>Q.p[v]);
            total+=boundary*(max(n,up)-t);
        }
        answer[delta]=total;
    }
    assert(answer[1]==minimal(P,u,Q,v));
    for(int d=2;d<=5;++d)assert(answer[d]>answer[d-1]);
    assert(answer[0]>answer[1]);
    return answer;
}
vector<array<int,3>> permutations(const array<int,3>&a) {
    vector<array<int,3>> out;array<int,3>p{0,1,2};
    do {if(a[0]==a[p[0]] && a[1]==a[p[1]] && a[2]==a[p[2]])out.push_back(p);}
    while(next_permutation(p.begin(),p.end()));
    return out;
}
int pair_index(int i,int j) {if(i>j)swap(i,j);return i==1?2:(j==1?0:1);}
vector<array<int,3>> plane_stabilizer(const array<const Plane*,3>& pp,
                                    const vector<array<int,3>>& perms) {
    array<unsigned long long,3> original{pp[0]->code[0],pp[1]->code[0],pp[2]->code[0]};
    vector<array<int,3>> equal;
    for(auto p:perms) {
        array<unsigned long long,3> transformed{};
        for(int i=0;i<3;++i)for(int j=i+1;j<3;++j)
            transformed[pair_index(i,j)]=pp[pair_index(p[i],p[j])]->code[p[i]>p[j]];
        if(transformed<original)return {};
        if(transformed==original)equal.push_back(p);
    }
    return equal;
}
int orbit_size(const array<int,3>&n,const vector<array<int,3>>&stabilizer,int group_size) {
    int fixed=0;
    for(auto p:stabilizer) {
        array<int,3> other{n[p[0]],n[p[1]],n[p[2]]};
        if(other<n)return 0;
        fixed+=other==n;
    }
    assert(fixed && group_size%fixed==0);return group_size/fixed;
}
Mask rotate(Mask bits,int shift,int m,Mask full) {
    shift%=m;return shift?((bits<<shift)|(bits>>(m-shift)))&full:bits;
}
bool baseline_point(const Point&p,const array<int,3>&a) {
    for(int i=0;i<3;++i) {
        bool yes=true;
        for(int j=0;j<3;++j)yes &= p[j]<=(i==j?a[i]+1:1);
        if(yes)return true;
    }
    return false;
}
Pool& get_pool(int core_id,int m) {
    auto key=make_pair(core_id,m);auto found=pools.find(key);
    if(found!=pools.end())return found->second;
    guard();assert(m>1 && m<127);Mask full=(Mask(1)<<m)-1;
    const auto&a=cores[core_id].a;
    Pool pool;
    // Multiplication by one common unit can send the first label to gcd(u,m).
    // Every positive proper divisor is retained, including nonunits.
    for(int u=1;u<m;++u)if(m%u==0)for(int v=1;v<m;++v) {
        normalized_pairs++;Mask abits=0;vector<int> residues;bool good=true;
        for(int y=0;y<=a[1]+1 && good;++y) {
            int width=y<=1?a[0]+2:2;
            for(int x=0;x<width;++x) {
                int residue=(x*u+y*v)%m;Mask bit=Mask(1)<<residue;
                if(abits&bit) {good=false;break;}
                abits|=bit;residues.push_back(residue);
            }
        }
        if(!good)continue;
        pair_pass++;Mask forbidden=0;
        for(int residue:residues)forbidden|=rotate(abits,(m-residue)%m,m,full);
        Mask allowed=full^forbidden;
        Mask rectangle=Mask(1)|(Mask(1)<<u)|(Mask(1)<<v)|(Mask(1)<<((u+v)%m));
        for(int w=1;w<m;++w)if(allowed&(Mask(1)<<w)) {
            Mask occupied=abits|rotate(abits,w,m,full);bool injective=true;
            for(int z=2;z<=a[2]+1;++z) {
                Mask layer=rotate(rectangle,z*w,m,full);
                if(layer&occupied) {injective=false;break;}
                occupied|=layer;
            }
            if(injective)pool.labels.push_back({u,v,w,occupied});
        }
    }
    pool_total+=pool.labels.size();
    return pools.emplace(key,std::move(pool)).first->second;
}
bool label_feasible(int core_id,const array<const Plane*,3>& pp,const array<int,3>&n,
                    int m,const Point&sums,int shape_id) {
    Pool& pool=get_pool(core_id,m);pool.shapes++;
    if(pool.labels.empty()) {empty_pool_shapes++;pool.rejected++;return false;}
    vector<Point> extra;
    const auto&a=cores[core_id].a;
    int point_count=1;
    for(int i=0;i<3;++i)for(int t=1;t<=n[i];++t) {
        Point p{};p[i]=t;point_count++;
        if(!baseline_point(p,a))extra.push_back(p);
    }
    for(int i=0;i<3;++i)for(int j=i+1;j<3;++j) {
        const Plane&P=*pp[pair_index(i,j)];
        for(int y=0;y<int(P.row.size());++y)for(int x=0;x<P.row[y];++x) {
            Point p{};p[i]=x+1;p[j]=y+1;point_count++;
            if(!baseline_point(p,a))extra.push_back(p);
        }
    }
    point_count+=a[0]+a[1]+a[2]+1;
    assert(point_count==m);
    assert(int(extra.size())+8+4*(a[0]+a[1]+a[2])==m);
    Mask full=(Mask(1)<<m)-1;
    for(const Label& label:pool.labels) {
        if((sums[0]*label.u+sums[1]*label.v+sums[2]*label.w-m*(m-1)/2)%m)continue;
        moment_pass++;Mask occupied=label.occupied;bool good=true;
        for(const auto&p:extra) {
            full_point_checks++;
            int residue=(p[0]*label.u+p[1]*label.v+p[2]*label.w)%m;
            Mask bit=Mask(1)<<residue;
            if(occupied&bit) {good=false;break;}
            occupied|=bit;
        }
        if(good) {
            assert(occupied==full);pool.feasible++;
            witnesses.push_back({shape_id,m,label.u,label.v,label.w});return true;
        }
    }
    pool.rejected++;return false;
}
int main(int argc,char**argv) {
    if(argc!=3) {cerr<<"usage: positive-branched-core <records.txt> <result.json>\n";return 1;}
    rlimit limit{120,121};assert(setrlimit(RLIMIT_CPU,&limit)==0);
    for(auto&aa:cap)for(int&v:aa)v=-999;
    vector<Core> paid_cores;int admissible_cores=0;
    for(int a=1;a<=5;++a)for(int b=a;b<=5;++b)for(int c=b;c<=5;++c) {
        int R=(a-1)*(a-1)+(b-1)*(b-1)+(c-1)*(c-1),k=2*R-8;
        if(R>20 || a+b+c>10 || b+c>8)continue;
        admissible_cores++;
        if(k>=BB[a][b]+BB[a][c]+BB[b][c]) {paid_cores.push_back({{a,b,c},k});continue;}
        cores.push_back({{a,b,c},k});array<int,3>aa{a,b,c};
        for(int i=0;i<3;++i)for(int j=i+1;j<3;++j) {
            int z=3-i-j,x=aa[i],y=aa[j];
            int v=BB[x][aa[z]]+BB[y][aa[z]]-k-1;
            cap[x][y]=max(cap[x][y],v);cap[y][x]=max(cap[y][x],v);
        }
    }
    assert(admissible_cores==22 && paid_cores.size()==6 && cores.size()==16);
    for(int a=1;a<=5;++a)for(int b=1;b<=5;++b)
        if(cap[a][b]>-99)boundary_limit=max(boundary_limit,cap[a][b]+a+b+5);
    assert(boundary_limit==28);
    generate(13);assert(allplanes==2674439);
    map<unsigned long long,pair<int,vector<int>>> unique_planes;
    for(auto&aa:profile)for(auto&pp:aa)for(auto&p:pp)
        unique_planes.emplace(p.code[0],make_pair(-1,p.row));
    int id=0;for(auto&[code,data]:unique_planes)data.first=id++;
    for(auto&aa:profile)for(auto&pp:aa) {
        for(auto&p:pp)p.id=unique_planes.at(p.code[0]).first;
        sort(pp.begin(),pp.end(),[](const auto&P,const auto&Q){return tie(P.g,P.code[0])<tie(Q.g,Q.code[0]);});
    }
    ofstream records(argv[1]);assert(records);
    records<<"BRANCHED_CORE_RECORDS_V1\n"<<cores.size()<<' '<<unique_planes.size()<<'\n';
    for(auto core:cores)records<<core.a[0]<<' '<<core.a[1]<<' '<<core.a[2]<<'\n';
    for(const auto&[code,data]:unique_planes) {
        records<<data.second.size();for(int width:data.second)records<<' '<<width;records<<'\n';
    }
    vector<array<long long,11>> core_records;
    for(int core_id=0;core_id<int(cores.size());++core_id) {
        const auto&core=cores[core_id];
        guard();auto[a,b,c]=core.a;
        const auto perms=permutations(core.a);
        auto&AB=profile[a][b];auto&AC=profile[a][c];auto&BC=profile[b][c];
        long long g_only=0,exact=0,geometry=0,weighted_geometry=0,local_class[4]{};
        for(const auto&P:AB)for(const auto&Q:AC) {
            if(core.k+P.g+Q.g-BB[b][c]>=0)break;
            int mx=minimal(P,0,Q,0);
            for(const auto&R:BC) {
                int nu=core.k+P.g+Q.g+R.g;
                if(nu>=0)break;
                g_only++;
                int my=minimal(P,1,R,0),mz=minimal(Q,1,R,1);
                if(nu+mx+my+mz>=0)continue;
                exact++;
                if(exact%8192==0)guard();
                const array<const Plane*,3> pp{&P,&Q,&R};
                const auto equal_perms=plane_stabilizer(pp,perms);
                if(equal_perms.empty())continue;
                canonical_skeletons++;
                auto cx=capacities(P,0,Q,0,a,c),cy=capacities(P,1,R,0,b,c),cz=capacities(Q,1,R,1,c,c);
                array<int,3> pmax{max(P.p[0],Q.p[0]),max(P.p[1],R.p[0]),max(Q.p[1],R.p[1])};
                int base=1+pmax[0]+pmax[1]+pmax[2]+P.n+Q.n+R.n+a+b+c+1;
                int Jax=P.n+Q.n+R.n+2*(a+b+c+1);
                int core_Jprime=a+b+c+1+a*(a+1)/2+b*(b+1)/2+c*(c+1)/2;
                int mixed_Jprime=core_Jprime+P.sum[0]+P.sum[1]-2*P.n
                    +Q.sum[0]+Q.sum[1]-2*Q.n+R.sum[0]+R.sum[1]-2*R.n;
                Point mixed_sums{P.sum[0]+Q.sum[0]+a+b+c+1+a*(a+1)/2,
                                 P.sum[1]+R.sum[0]+a+b+c+1+b*(b+1)/2,
                                 Q.sum[1]+R.sum[1]+a+b+c+1+c*(c+1)/2};
                for(int dx=0;dx<=5;++dx)for(int dy=0;dy<=5;++dy)for(int dz=0;dz<=5;++dz) {
                    if(nu+cx[dx]+cy[dy]+cz[dz]>=0)continue;
                    array<int,3>n{pmax[0]+dx,pmax[1]+dy,pmax[2]+dz};
                    int orbit=orbit_size(n,equal_perms,int(perms.size()));if(!orbit)continue;
                    int m=base+dx+dy+dz,C=Jax+nu+cx[dx]+cy[dy]+cz[dz];
                    assert(C>=0 && C<Jax);
                    Point sums=mixed_sums;int Jprime=mixed_Jprime;
                    for(int i=0;i<3;++i) {sums[i]+=n[i]*(n[i]+1)/2;Jprime+=(n[i]-1)*(n[i]-2)/2;}
                    int D=max({n[0],n[1],n[2],P.L+2,Q.L+2,R.L+2,c+3});
                    long long product=1LL*n[0]*n[1]*n[2];
                    long long numerator=3*m*product-4LL*(sums[0]*n[1]*n[2]+sums[1]*n[0]*n[2]+sums[2]*n[0]*n[1]);
                    int classification;
                    if(C>=Jprime)classification=0;
                    else if(numerator>=0 && numerator*D*(m+1)>(m-2)*m*product)classification=1;
                    else classification=label_feasible(core_id,pp,n,m,sums,int(negative_geometry))?3:2;
                    classifications[classification]++;local_class[classification]++;
                    records<<core_id<<' '<<P.id<<' '<<Q.id<<' '<<R.id<<' '
                        <<n[0]<<' '<<n[1]<<' '<<n[2]<<' '<<m<<' '<<C<<' '<<Jprime<<' '
                        <<numerator<<' '<<D<<' '<<classification<<'\n';
                    geometry++;negative_geometry++;weighted_geometry+=orbit;by_m[m]++;
                    if(negative_geometry%8192==0)guard();
                }
            }
        }
        budget_skeleton+=g_only;exact_skeleton+=exact;raw_geometry+=weighted_geometry;
        core_records.push_back({(long long)AB.size(),(long long)AC.size(),(long long)BC.size(),
            g_only,exact,geometry,weighted_geometry,local_class[0],local_class[1],local_class[2],local_class[3]});
        cout<<a<<b<<c<<": "<<geometry<<" orbits; classes "<<local_class[0]<<','<<local_class[1]<<','
            <<local_class[2]<<','<<local_class[3]<<"; CPU "<<cpu()<<'\n';cout.flush();
    }
    records.close();assert(records);guard();
    ofstream out(argv[2]);assert(out);out.precision(9);
    out<<"{\n\"complete\":true,\n\"certificate_pass\":"<<(classifications[3]==0?"true":"false")
       <<",\n\"admissible_cores\":"<<admissible_cores<<",\n\"paper_paid_cores\":"<<paid_cores.size()
       <<",\n\"cores\":[\n";
    for(size_t i=0;i<cores.size();++i) {
        if(i)out<<",\n";auto a=cores[i].a;const auto&r=core_records[i];
        out<<"{\"arms\":["<<a[0]<<','<<a[1]<<','<<a[2]<<"],\"plane_counts\":["<<r[0]<<','<<r[1]<<','<<r[2]
           <<"],\"negative_budget_skeletons\":"<<r[3]<<",\"negative_exact_skeletons\":"<<r[4]
           <<",\"negative_shape_orbits\":"<<r[5]<<",\"weighted_shapes_with_sorted_arms\":"<<r[6]
           <<",\"class_counts\":["<<r[7]<<','<<r[8]<<','<<r[9]<<','<<r[10]<<"]}";
    }
    out<<"\n],\n\"allplanes\":"<<allplanes<<",\n\"boundary_limit\":"<<boundary_limit
       <<",\n\"retained_plane_union\":"<<unique_planes.size()
       <<",\n\"negative_budget_skeletons\":"<<budget_skeleton
       <<",\n\"negative_exact_skeletons\":"<<exact_skeleton<<",\n\"negative_geometries\":"<<negative_geometry
       <<",\n\"canonical_skeletons\":"<<canonical_skeletons<<",\n\"weighted_shapes_with_sorted_arms\":"<<raw_geometry
       <<",\n\"class_counts\":["<<classifications[0]<<','<<classifications[1]<<','<<classifications[2]<<','<<classifications[3]<<']'
       <<",\n\"by_m\":{";
    bool first=true;for(auto[m,n]:by_m) {if(!first)out<<',';first=false;out<<'\"'<<m<<"\":"<<n;}
    out<<"},\n\"normalized_nonzero_pairs\":"<<normalized_pairs<<",\n\"base_pair_pass\":"<<pair_pass
       <<",\n\"baseline_label_pool_size\":"<<pool_total<<",\n\"first_moment_pass\":"<<moment_pass
       <<",\n\"extra_point_checks\":"<<full_point_checks<<",\n\"empty_pool_shapes\":"<<empty_pool_shapes
       <<",\n\"groups\":[";
    first=true;for(const auto&[key,pool]:pools) {
        if(!first)out<<',';first=false;
        out<<'['<<key.first<<','<<key.second<<','<<pool.shapes<<','<<pool.labels.size()<<','<<pool.rejected<<','<<pool.feasible<<']';
    }
    out<<"],\n\"witnesses\":[";
    first=true;for(const auto&w:witnesses) {
        if(!first)out<<',';first=false;out<<'[';
        for(int i=0;i<5;++i) {if(i)out<<',';out<<w[i];}out<<']';
    }
    out<<"],\n\"cpu_soft_seconds\":120,\n\"cpu_hard_seconds\":121,\n\"cpu_active_seconds\":119,\n\"cpu_seconds\":"<<cpu()<<"\n}\n";
    out.close();assert(out);
    cout<<"Complete: "<<negative_geometry<<" shape orbits, "<<classifications[3]
        <<" unresolved label shapes; "<<cpu()<<" CPU seconds\n";
}

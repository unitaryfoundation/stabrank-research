// Integer certificate for the two sparse estimates in FIVE.md.
// Only arrays indexed by at most 32 masks and by lengths through 150.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>

namespace {
using std::max;
using std::min;
using I = std::int64_t;
using Row = std::array<int,32>;
using Prices = std::array<I,32>;
constexpr I one = 1000000000, high = 707106782;
static_assert(2*high*high>one*one);
constexpr int T = 30, N = 5*T+1;
using Slice = std::array<I,N>;

void require(bool valid, const char* why) {
    if (!valid) throw std::logic_error(why);
}
int stage(int x) {
    int j=0;
    for (; x; x>>=1) ++j;
    return j;
}
bool singleton(int x) { return x>0 && !(x&(x-1)); }
int odd(int x) {
    x^=x>>4;
    x^=x>>2;
    return (x^(x>>1))&1;
}

struct Search {
    const int L, n0, a; // strict lower density in thousandths, first size, coefficient
    int p, cut, end;    // number of rows, first row with a deletion, first weight endpoint
    I goal;
    int u[6]{}, v[6]{}, M[6]{}, H[8]{};
    Slice f{};
    Row count[6]{}, wt[6]{}, lost{};
    I bound[6]{}, suffix[6]{};
    I calls=0, retained=0, restored=0, rejected=0;

    explicit Search(bool weighted) : L(weighted ? 4377 : 4000),
        n0(weighted ? 27 : 25), a(weighted ? 641 : 0) {
        for (int i=0;i<8;++i) H[i]=1+L*i/1000;
        for (int s=0;s<N;++s) f[s]=price(s,s);
        for (int i=1;i<N;++i) require(f[i-1]>=f[i],"decrease");
        require(31*f[T+1]<one/500,"long tail");
        v[0]=5;
    }
    I price(int e,int s) const {
        // Upper rounding of (1+a*s/(1000*n0))*2^(-e/2), in billionths.
        if (e>=80) return 1;
        I top=(e%2 ? high : one)*(1000*n0+a*s);
        I bot=I(1000*n0)<<(e/2);
        return (top+bot-1)/bot;
    }

    // Without a deletion, pair each index with its translate by row 1.
    // At the two endpoints of its negative coefficient the affine bound
    // is the sum or the larger of the two charges.
    I pair(int h,int overlap,int y) const {
        if (h+u[1]<H[2]) return 0;
        int s=h+overlap, t=h+u[1]-overlap;
        I x=s>=y ? f[s] : 0, z=t>=y ? f[t] : 0;
        return end ? max(x,z) : x+z;
    }

    I layer(int i) const {
        // A and B give unconstrained and constrained upper bounds.
        // The constrained half must include the chosen basis row.
        int y=v[i], start=u[i], last=M[i], first=1;
        Slice A,B,C,E;
        constexpr I bad=-100*one;
        if (i<cut) {
            if (i==1) return end*f[y];
            first=2;
            last-=u[1];
            for (int h=start;h<=last;++h) {
                A[h]=0;
                B[h]=bad;
                for (int s=0;s<=u[1];++s) {
                    I q=pair(h,s,y);
                    A[h]=max(A[h],q);
                    if (h+s==y && h+u[1]>=H[2]) B[h]=q;
                }
            }
        } else {
            for (int h=start;h<=last;++h) {
                A[h]=f[max(y,h)];
                B[h]=h<=y ? A[h] : bad;
            }
        }
        for (int j=first;j<i;++j) {
            int n=u[j];
            last-=n;
            for (int h=start;h<=last;++h) {
                I x=0,z=bad;
                for (int s=0;s<=n;++s) {
                    x=max(x,A[h+s]+A[h+n-s]);
                    z=max(z,B[h+s]+A[h+n-s]);
                }
                C[h]=x;
                E[h]=z;
            }
            for (int h=start;h<=last;++h) {
                A[h]=C[h];
                B[h]=E[h];
            }
        }
        return B[start];
    }

    // Spend common coefficients on x_i+x_j+x_(i+j)<=2.
    I triples(Prices& z,int n) const {
        I gain=0;
        for (int i=1;i<n;++i) if (z[i])
        for (int j=i+1;j<n;++j) if (z[j]) {
            int k=i^j;
            if (k<=j) continue;
            I s=min({z[i],z[j],z[k]});
            gain+=s;
            z[i]-=s; z[j]-=s; z[k]-=s;
        }
        return gain;
    }

    // In the remaining full lists there are four deleted columns.
    // Their order is irrelevant. Index them by nonzero binary columns
    // of length five that vanish on the unaffected prefix.
    void columns(int depth,int low,bool seen) {
        int b=1<<(cut-1);
        if (depth<4) {
            for (int col=low;col<32;col+=b) {
                for (int i=1;i<32;++i) lost[i]+=odd(col&i);
                columns(depth+1,col,seen || (col&b));
                for (int i=1;i<32;++i) lost[i]-=odd(col&i);
            }
            return;
        }
        if (!seen) return;
        ++restored;
        int m=M[5]+4;
        const Row& w=wt[5];
        Row s, r;
        Prices z{};
        I sum=0;
        for (int i=1;i<32;++i) {
            s[i]=w[i]+lost[i];
            int d=s[i]-v[stage(i)];
            r[i]=d<0 ? -1 : min({lost[i]/2,7*s[i]/m-1,d/2});
            if (r[i]<0 && singleton(i)) return;
            if (r[i]>=0) {
                z[i]=price(s[i]-2*r[i],w[i]);
                sum+=z[i];
            }
        }
        if (sum<goal) return;
        // Each basis mask is active. Joining one of them to any other
        // active mask gives a rank bound on the latter's repetitions.
        for (int i=1;i<32;++i) if (z[i]) {
            int d=r[i];
            for (int j=1;j<32;j*=2) if (i!=j) {
                int u=(s[i]+s[j]+s[i^j])/2;
                d=min(d,7*u/m-2);
            }
            if (d<0 && singleton(i)) return;
            if (d<r[i]) {
                sum-=z[i];
                r[i]=d;
                z[i]=d<0 ? 0 : price(s[i]-2*d,w[i]);
                sum+=z[i];
            }
        }
        if (sum<goal) return;
        auto triple=[&](int i,int j,int k) {
            return k<b || 7*(s[i]+s[j]+s[k])<6*m;
        };
        // Share a coefficient across the short triples first.
        Row degree{};
        for (int pass=0;pass<2;++pass) {
            Prices spent{};
            for (int i=1;i<32;++i) for (int j=i+1;j<32;++j) {
                int k=i^j;
                if (k<=j || !z[i] || !z[j] || !z[k]) continue;
                if (max({s[i],s[j],s[k]})>6 || !triple(i,j,k)) continue;
                if (pass==0) {
                    ++degree[i]; ++degree[j]; ++degree[k];
                } else {
                    I q=min({z[i]/degree[i],z[j]/degree[j],z[k]/degree[k]});
                    spent[i]+=q; spent[j]+=q; spent[k]+=q;
                    sum-=q;
                }
            }
            for (int i=1;i<32;++i) z[i]-=spent[i];
        }
        for (int i=1;i<32;++i) if (z[i])
        for (int j=i+1;j<32;++j) if (z[j]) {
            int k=i^j;
            if (k<=j || !triple(i,j,k)) continue;
            I q=min({z[i],z[j],z[k]});
            sum-=q;
            z[i]-=q; z[j]-=q; z[k]-=q;
        }
        // At least one of two incompatible multiplicity estimates
        // necessarily loses a factor of two.
        for (int i=1;i<32;++i) if (z[i])
        for (int j=i+1;j<32;++j) if (z[j]) {
            int u=(s[i]+s[j]+s[i^j])/2;
            int intersection=u-s[i^j];
            if (r[i]+r[j]>7*u/m-2+7*intersection/m) {
                I q=min(z[i],z[j]);
                sum-=q/2;
                z[i]-=q; z[j]-=q;
            }
        }
        if (sum>=goal) {
            ++rejected;
            if (rejected<3) {
                std::cout<<"residual "<<sum<<" at cut "<<cut<<'\n';
                for (int i=1;i<32;++i) std::cout<<w[i]<<'+'<<lost[i]<<' ';
                std::cout<<'\n';
            }
        }
    }

    void inspect() {
        ++retained;
        const Row& w=wt[p];
        int b=1<<(cut-1);
        int del=p==5 ? 2*((1000*M[p]-5*L-1)/(L-2000)) : 0;
        if (p==5 && del<4) return;
        Prices z{};
        I sum=0;
        for (int i=1;i<(1<<p);++i) {
            int y=v[stage(i)];
            if (i<b) {
                z[i]=w[i]<y ? 0 : f[w[i]];
            } else if (p<5) {
                z[i]=f[max(y,w[i])];
            } else {
                // r deleted positions of this mask. It has at most
                // 2^d representatives. Try all plausible values of r.
                for (int r=(i==b ? 1 : 0);r<=del;++r) {
                    int s=w[i]+r;
                    if (s<y) continue;
                    int d=min({r/2,(1000*s-1)/L-1,(s-y)/2});
                    if (d>=0) z[i]=max(z[i],price(s-2*d,w[i]));
                }
                if (!z[i] && singleton(i)) return;
            }
            sum+=z[i];
        }
        if (sum<goal) return;
        if (p<5) {
            sum-=triples(z,b);
            if (sum>=goal) ++rejected;
            return;
        }
        for (int i=1;i<32;++i) if (z[i])
        for (int j=i+1;j<32;++j) if (z[j]) {
            int k=i^j;
            if (k<=j || !z[k]) continue;
            if (k>=b && (w[i]+w[j]+w[k])/2+del>=H[3]) continue;
            I q=min({z[i],z[j],z[k]});
            sum-=q;
            z[i]-=q; z[j]-=q; z[k]-=q;
        }
        if (sum<goal) return;
        require(del==4,"unhandled deletion count");
        columns(0,b,false);
    }

    // Enumerate the retained columns by their first nonzero row.
    // Adding row i divides each existing column type into two types.
    void extend(int i,int j,int left,I sum) {
        if (sum+suffix[i]<goal) return;
        int b=1<<(i-1);
        const Row& prev=count[i-1];
        Row& now=count[i];
        while (j<b && !prev[j]) {
            now[j]=now[j+b]=0;
            ++j;
        }
        if (j<b) {
            for (int t=0;t<=min(prev[j],left);++t) {
                now[j]=prev[j]-t; now[j+b]=t;
                extend(i,j+1,left-t,sum);
            }
            return;
        }
        if (i<cut && left) return;
        if (i>=cut && v[i]>v[i-1] && left && (i>cut || v[i]>7)) return;
        now[b]=u[i];
        const Row& old=wt[i-1];
        Row& w=wt[i];
        for (int a=0;a<b;++a) {
            w[a]=old[a];
            w[a+b]=old[a]+v[i]-left;
        }
        for (int q=1;q<b;++q) if (now[q+b])
            for (int a=1;a<b;++a) if (odd(q&a)) w[a+b]-=2*now[q+b];
        I add=0;
        if (i>=cut) {
            for (int a=b;a<2*b;++a) add+=f[max(w[a],v[i])];
        } else if (i==1) {
            add=end*f[w[1]];
        } else {
            for (int a=b;a<2*b;a+=2) {
                int h=(w[a]+w[a+1]-u[1])/2;
                add+=pair(h,w[a]-h,v[i]);
            }
        }
        if (i<p) extend(i+1,1,v[i+1]-u[i+1],sum+add);
        else if (sum+add>=goal) inspect();
    }

    void profiles(int i,I sum) {
        int b=1<<(i-1);
        for (int y=v[i-1];y<=T;++y) {
            if (sum+((1<<p)-b)*f[y]<goal) break;
            v[i]=y;
            int lo=i==1 ? y : max(0,H[i]-M[i-1]);
            if (i==5) lo=max(lo,n0-M[i-1]);
            if (i>=cut) lo=max(lo,H[i+1]-2-M[i-1]);
            if (i==1 && i==cut && y<7) continue;
            for (int w=lo;w<=y;++w) {
                M[i]=M[i-1]+w;
                if (M[i]<y || (i==cut && y<7 && w==y)) continue;
                u[i]=w;
                ++calls;
                I s=layer(i);
                if (s<0) continue;
                bound[i]=s;
                if (i<p) profiles(i+1,sum+s);
                else if (sum+s>=goal) {
                    for (int j=p;j>=1;--j)
                        suffix[j]=bound[j]+(j<p ? suffix[j+1] : 0);
                    extend(1,1,v[1]-u[1],0);
                }
            }
        }
    }
    void run() {
        for (p=1;p<=5;++p) {
            goal=p==5 ? one : 997000000;
            calls=retained=restored=rejected=0;
            for (cut=1;cut<=min(p+1,5);++cut) {
                // If the first row loses a coordinate it has no endpoint.
                for (end=(cut==1 ? 1 : 0);end<=1;++end) profiles(1,0);
            }
            std::cout<<"L "<<L<<" p "<<p<<" layers "<<calls
                     <<" retained "<<retained<<" full "<<restored
                     <<" failed "<<rejected<<std::endl;
            require(!rejected,"surviving profile");
        }
    }
};
}

int main() {
    for (bool weighted : {false,true}) Search(weighted).run();
    std::cout<<"PASS\n";
}

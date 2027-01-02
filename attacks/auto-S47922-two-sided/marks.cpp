// Enumerate RM(2,7), first without the constant monomial, then by complementation.
// Each output row is p, full weight, marked weight, signed mark sum, word count.
#include <array>
#include <bit>
#include <cstdint>
#include <cstdio>

using Word = __uint128_t;
constexpr int marks[2][25] = {
    {14,118,120,0,31,105,24,96,49,84,99,126,11,50,74,41,66,102,117,1,28,37,64,70,48},
    {4,26,41,32,78,90,73,76,96,101,68,11,87,119,97,33,107,38,98,57,66,118,59,17}
};
static std::uint32_t counts[2][129][26][25];

int main() {
    std::array<Word,28> gen{};
    std::uint32_t pos[2][28]{};
    int j = 0;
    for (int a=0; a<7; ++a) for (int b=0; b<=a; ++b) {
        for (int x=0; x<128; ++x) if ((x>>a&1) && (x>>b&1)) gen[j] |= Word(1)<<x;
        for (int side=0; side<2; ++side) for (int i=0; i<25-side; ++i)
            pos[side][j] |= std::uint32_t(gen[j] >> marks[side][i] & 1)<<i;
        ++j;
    }
    Word w=0;
    std::uint32_t z[2]{};
    std::fprintf(stderr,"Largest table is 2 x 129 x 26 x 25 unsigned 32-bit counts\n");
    for (unsigned i=0; i<(1u<<28); ++i) {
        if (i) {
            int bit=std::countr_zero(i);
            w ^= gen[bit];
            for (int side=0; side<2; ++side) z[side] ^= pos[side][bit];
        }
        int weight=std::popcount(std::uint64_t(w))+std::popcount(std::uint64_t(w>>64));
        for (int side=0; side<2; ++side) {
            int ones=std::popcount(z[side]);
            int sign=std::popcount(z[side]>>(13-side))-std::popcount(z[side]&4095u);
            ++counts[side][weight][ones][12+sign];
        }
    }
    for (int side=0; side<2; ++side) {
        int p=25-side;
        std::printf("marks %d",p);
        for (int i=0; i<p; ++i) std::printf(" %d",marks[side][i]);
        std::puts("");
        for (int w=0; w<=128; ++w) for (int z=0; z<=p; ++z) for (int l=-12; l<=12; ++l) {
            auto cnt=counts[side][w][z][12+l]+counts[side][128-w][p-z][12-l];
            if (cnt) std::printf("%d %d %d %d %u\n",p,w,z,l,cnt);
        }
    }
}

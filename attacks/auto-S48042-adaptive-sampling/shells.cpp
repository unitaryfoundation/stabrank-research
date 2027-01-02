// Exact counts in the binary shells of Section 6, C++20.
// Input is n, d and n nonnegative integers less than 2^d.
// The output has d rows of n+1 integer counts.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <vector>

using U = std::uint64_t;

template<int K>
void count_shells(int n, int d, const std::vector<U>& col) {
    using Word = std::array<U, K>;
    std::vector<Word> rows(d);
    for (int j = 0; j < d; ++j)
        for (int i = 0; i < n; ++i)
            rows[j][i/64] |= ((col[i] >> j) & 1) << (i%64);

    // Enumerate the bottom b bits in ordinary order. The rest are in
    // binary reflected Gray order. The highest set bit is unchanged.
    int b = std::min(13, d);
    std::vector<Word> low(1 << b);
    Word high{};
    for (int j = 0; j < d; ++j) {
        std::vector<U> counts(n+1);
        if (j < b) {
            int m = 1 << j;
            for (int i = 0; i < m; ++i) {
                int w = 0;
                for (int a = 0; a < K; ++a) {
                    low[m+i][a] = low[i][a] ^ rows[j][a];
                    w += std::popcount(low[m+i][a]);
                }
                ++counts[w];
            }
        } else {
            U m = U(1) << (j-b);
            for (U t = m; t < 2*m; ++t) {
                int changed = b + std::countr_zero(t);
                for (int a = 0; a < K; ++a)
                    high[a] ^= rows[changed][a];
                for (const Word& x : low) {
                    int w = 0;
                    for (int a = 0; a < K; ++a)
                        w += std::popcount(high[a] ^ x[a]);
                    ++counts[w];
                }
            }
        }
        for (U count : counts)
            std::cout << count << ' ';
        std::cout << '\n';
    }
}

int main() {
    int n, d;
    if (!(std::cin >> n >> d) || n < 1 || n > 192 || d < 1 || d > 36)
        return 1;
    std::vector<U> col(n);
    for (U& x : col)
        if (!(std::cin >> x) || (x >> d) != 0)
            return 1;
    if (n <= 128)
        count_shells<2>(n, d, col);
    else
        count_shells<3>(n, d, col);
}

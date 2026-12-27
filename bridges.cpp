// SPDX-License-Identifier: Apache-2.0
// Strict-start, weak-end irreducible bridges on the square lattice.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>

constexpr int cap = 28;
bool seen[cap+2][2*cap+3];
int cross[cap+1];
std::uint64_t count_by[cap+1][cap+1];
int limit;

void walk(int n, int x, int h, int high) {
    int low = h;
    for (int i=1; i<h; ++i) {
        if (cross[i] == 1) {
            low=i;
            break;
        }
    }
    if (h==high && low==h) ++count_by[n][h];
    if (n==limit || n+h+high-2*low>limit) return;
    seen[h][x]=true;
    if (!seen[h][x+1]) walk(n+1,x+1,h,high);
    if (!seen[h][x-1]) walk(n+1,x-1,h,high);
    if (!seen[h+1][x]) {
        ++cross[h];
        walk(n+1,x,h+1,std::max(high,h+1));
        --cross[h];
    }
    if (h>1 && !seen[h-1][x]) {
        ++cross[h-1];
        walk(n+1,x,h-1,high);
        --cross[h-1];
    }
    seen[h][x]=false;
}
int main(int argc, char** argv) {
    limit = argc==2 ? std::atoi(argv[1]) : 0;
    if (limit<1 || limit>cap) return 2;
    walk(1,cap+1,1,1);
    for(int n=1;n<=limit;++n)
        for(int h=1;h<=n;++h)
            if(count_by[n][h])
                std::cout<<n<<" "<<h<<" "<<count_by[n][h]<<"\n";
}

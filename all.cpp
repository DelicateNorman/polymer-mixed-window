// SPDX-License-Identifier: Apache-2.0
// Count all bridges by span. No irreducibility pruning.
#include <cstdint>
#include <iostream>

constexpr int nmax=22, stride=2*nmax+5;
std::uint64_t totals[nmax+1][nmax+1];
bool occupied[stride*(nmax+3)];
constexpr int moves[]={1,-1,stride,-stride};

void extend(int p,int n,int peak) {
    int height=p/stride;
    if (height>=peak) {
        ++totals[n][height];
        peak=height;
    }
    if (n==nmax) return;
    occupied[p]=true;
    for (int d: moves) if (!occupied[p+d]) extend(p+d,n+1,peak);
    occupied[p]=false;
}
int main() {
    for (int col=0;col<stride;++col) occupied[col]=true;
    extend(stride+stride/2,1,0);
    for (int n=1;n<=nmax;++n)
        for (int j=1;j<=n;++j)
            if(totals[n][j])
                std::cout<<n<<" "<<j<<" "<<totals[n][j]<<"\n";
}

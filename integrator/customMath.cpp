#include <cmath>

long unsigned int fact(unsigned int const& x){
    long unsigned int res = 1;
    if (x == 0) return 1;
    for (int i(1); i <= x; ++i) {
        res *= i;
    }
    return res;
}

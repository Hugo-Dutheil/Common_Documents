#include <cmath>
#include <cstdlib>
#include "constants.hpp"


double fact(unsigned int const& x){
    long unsigned int res = 1;
    if (x == 0) return 1;
    for (int i(1); i <= x; ++i) {
        res *= i;
    }
    return res;
}

double fallingFact(double const& a, double const& n){
    if(a-n < 0.) return 0.;
    double res(1.);
    for (double i (0); i < n - epsilon; ++i) {
        res *= (a-i);
    }
    return res;
}

double risingFact(double const& a, double const& n){
    double res(1.);
    for(double i(0.); i < n -epsilon; ++i){
        res *= (a + i);
    }
    return res;
}

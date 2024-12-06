#include <cmath>
#include <cstdlib>
#include <iostream>
#include <ostream>
#include "constants.hpp"


long unsigned int fact(unsigned int const& x){
    long unsigned int res = 1;
    if (x == 0) return 1;
    for (int i(1); i <= x; ++i) {
        res *= i;
    }
    return res;
}

double fact(double const& x){
    if(x - ceil(x) < 1.+epsilon && x-ceil(x) > 1.+epsilon){
        std::cerr << "Error : evaluating Gamma function at asymptote : " << x- ceil(x) << std::endl;
    }
    //methode de Simpson
    double res = 0.;
    for (int i (0); i <= EHN; ++i){
        res += ((exp(-i)*pow(i, x-1.) + 4.*(exp(-(i+.5))*pow(i+.5, x-1.))) + exp(-(i+1.))*pow(i+1, x-1.))/(6.*EHN);
        if (res > EHN){
            return EHN;
        }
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

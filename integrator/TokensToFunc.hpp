#pragma once

#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <optional>
#include "constants.hpp"
#include "customMath.hpp"




class var {

private:
    std::optional<double> beginRange;
    std::optional<double> endRange;
    std::optional<double> value;
public:
    void checkRange () {
        if(!value.has_value()){
            if(!beginRange.has_value()){
                std::cerr << "Error : Expecting either a value or a range\n";
                exit(EXIT_FAILURE);
            }
            if(!endRange.has_value()){
                std::cerr  << "Error : No end of range\n";
                exit(EXIT_FAILURE);
            }
        }
    }
};

struct hyperGeo {
    double prefactor;
    double a;
    double b;
    double c;
    var var;
    int ordreDeriv;

    void applyDeriv (){
        prefactor *= CM::risingFact(a, ordreDeriv)*CM::risingFact(b, ordreDeriv)/CM::risingFact(c,ordreDeriv);
        a += ordreDeriv; b += ordreDeriv; c+= ordreDeriv;
    }

    double evaluate(double const& x) {
        double res (0);
        for (int n (0); n <= std::max(std::max(a,b), c); ++n) {
            res += CM::risingFact(a, n) * CM::risingFact(b, n) * std::pow(x, n)/CM::risingFact(c, n);
        }
        return res;
    }
};

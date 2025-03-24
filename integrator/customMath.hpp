
#pragma once

#include <vector>
#include <variant>
#include <string>
#include <cmath>
#include "constants.hpp"

namespace CM {
    long unsigned int fact_int(unsigned int const& x);
    double fact(double const& x);
    double fallingFact(double const& a, double const& n);
    double risingFact(double const& a, double const& n);
    double exp(double const& x);
}

class hyperGeo {
private:
    double prefactor;
    std::vector<double> top;
    std::vector<double> bot;
    std::variant<double, std::string> identifier;

    int ordreDeriv;
public:
    hyperGeo(std::variant<double, std::string> const& ident, double const& prefact, std::vector<double> const& top_, std::vector<double> const& bot_);

    void applyDeriv ();

    double evaluateVal(double const& x) const;
};

class expFunc : public hyperGeo {
public:
    expFunc(double x);
    double exp(double const& x);
};

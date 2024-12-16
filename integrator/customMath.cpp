#include <cmath>
#include <cstdlib>
#include <iostream>
#include <ostream>
#include "constants.hpp"
#include <variant>
#include <vector>
#include "customMath.hpp"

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


    hyperGeo::hyperGeo(std::variant<double, std::string> const& ident, double const& prefact, std::vector<double> const& top_, std::vector<double> const& bot_)
    : prefactor(prefact), top(top_), bot(bot_) {}

    void hyperGeo::applyDeriv (){
        for (size_t i(0); i < top.size(); i++){
            prefactor *= risingFact(top.at(i), ordreDeriv);
            top.at(i) += ordreDeriv;
        }
        for (size_t i(0); i < bot.size(); ++i){
            prefactor /= risingFact(bot.at(i), ordreDeriv);
            bot.at(i) += ordreDeriv;
        }
    }

    double hyperGeo::evaluateVal(double const& x) const{
        double res (0);
        int n (0);
        std::cout  << "Entered evaluation\n";
        while (n <= EHN) {
            std::cout << "iteration " << n << std::endl;
            double interRes = 1.;
            for(auto const& coef : top){
                interRes *= risingFact(coef, n);
            }
            for (auto const& coef : bot){
                interRes /= risingFact(coef, n);
            }
            interRes *= pow(x, n);
            res += interRes;
            ++n;
        }
        std::cout  << "Finished evaluation\n";
        return res;
    }

expFunc::expFunc(double x) : hyperGeo(x, 1., {1.}, {1.}) {}
namespace CM {
    double exp(double const& x) {
        expFunc temp (x);
        return temp.evaluateVal(x);
    }
}

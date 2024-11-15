#pragma once

#include <algorithm>
#include <array>
#include <cmath>
#include <cstddef>
#include <cstdlib>
#include <iostream>
#include <optional>
#include <vector>
#include "constants.hpp"
#include "customMath.hpp"




class var {

private:
    std::optional<double> beginRange;
    std::optional<double> endRange;
    std::optional<double> value;
public:
    var (double const& val) : value (val){}
    var (double const& beg, double const& end) : beginRange(beg), endRange(end) {}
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

    std::array<std::optional<double>,2> getRange(){
        if(beginRange.has_value() && endRange.has_value()){
            return {beginRange, endRange};
        }
        return{};
    }
    std::optional<double> getVal(){
        if(beginRange.has_value()){
            return beginRange;
        }
        return{};
    }
};

struct hyperGeo {
    double prefactor;
    std::vector<double> top;
    std::vector<double> bot;
    var var;
    int ordreDeriv;

    void applyDeriv (){
        for (size_t i(0); i < top.size(); i++){
            prefactor *= CM::risingFact(top.at(i), ordreDeriv);
            top.at(i) += ordreDeriv;
        }
        for (size_t i(0); i < bot.size(); ++i){
            prefactor /= CM::risingFact(bot.at(i), ordreDeriv);
            bot.at(i) += ordreDeriv;
        }
    }

    double evaluateVal(double const& x) {
        double res (0);
        int n (0);
        while (n <= EHN) {
            double interRes = 1.;
            for(auto const& coef : top){
                interRes *= CM::risingFact(coef, n);
            }
            for (auto const& coef : bot){
                interRes /= CM::risingFact(coef, n);
            }
            interRes *= pow(x, n);
            res += interRes;
            ++n;
        }
        return res;
    }

    std::vector evaluate() {
        var.checkRange();
        if(var.getVal().has_value()){
            return evaluateVal(*var.getVal());
        }
        ret
    }
};

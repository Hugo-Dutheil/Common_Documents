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
#include "tokenization.hpp"

class expression;


class var {

private:
    std::optional<double> beginRange;
    std::optional<double> endRange;
    std::optional<expression> value;
public:
    var (double const& val) : value (val){}
    var (double const& beg, double const& end) : beginRange(beg), endRange(end) {}
    void checkRange () const{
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

    std::array<std::optional<double>,2> getRange()const{
        if(beginRange.has_value() && endRange.has_value()){
            return {beginRange, endRange};
        }
        return{};
    }
    std::optional<double> getVal() const{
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
    var Var;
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

    double evaluateVal(double const& x) const{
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

    std::vector<double> evaluate() const{
        Var.checkRange();
        if(Var.getVal().has_value()){
            return {evaluateVal(*Var.getVal())};
        }
        std::vector<double> res({});
        for(double i(0.); i < Npoints + epsilon; ++i){
            res.push_back(evaluateVal(*Var.getRange().at(0) + i*(*Var.getRange().at(1) - *Var.getRange().at(1))/Npoints));
        }
        return res;
    }
};

class expression {

private :
    std::vector<Token> tokenList;
    std::vector<var> LocalVarList ();
public :
    inline expression(std::vector<Token> const& tokens) : tokenList(tokens){}
    inline void addToken (Token newToken) {
        tokenList.push_back(newToken);
    }
    inline std::optional<Token> getToken(size_t const& where) const{
        if(where >= tokenList.size()) return{};
        return tokenList.at(where);
    }
};

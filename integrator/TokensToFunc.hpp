#pragma once

#include <array>
#include <cmath>
#include <cstddef>
#include <cstdlib>
#include <iostream>
#include <memory>
#include <optional>
#include <string>
#include <vector>
#include "constants.hpp"
#include "customMath.hpp"
#include "tokenization.hpp"

class expression;


class var {

private:
    std::string name;
    expression* value;
public:
    explicit var (std::string _name, expression* val) : name(_name), value (val){}
    ~var(){
        value = nullptr;
    }

    inline expression* getVal() const{
        return value;
    }
    inline std::string getName() const {return name;}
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
};

struct expression {

    std::vector<Token> tokenList;
    std::vector<var> LocalVarList ();
    //std::unique_ptr<TokenNode> root;

    explicit expression(std::vector<Token> const& tokens) : tokenList(tokens){}

    inline std::optional<Token> getToken(size_t const& where) const{
        if(where >= tokenList.size()) return{};
        return tokenList.at(where);
    }
    inline std::vector<Token> getTokens() const {return tokenList;}

    inline void addToken(Token const& token){
        tokenList.push_back(token);
    }

    inline void removeToken(size_t const& where){
        tokenList.erase(tokenList.begin() + where);
    }
    inline void removeToken(size_t const& from, size_t const& to){
        tokenList.erase(tokenList.begin() + from, tokenList.begin()+to);
    }

    inline void addToken(size_t const& where, Token token){
        tokenList.insert(tokenList.begin()+where, token);
    }

};

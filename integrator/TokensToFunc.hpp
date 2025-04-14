#pragma once

#include <cmath>
#include <cstddef>
#include <cstdlib>
#include <optional>
#include <string>
#include <vector>
#include "tokenization.hpp"

class expression;


class var {

private:
    std::string name;
  std::vector<std::string> dependencies;
public:
    explicit var (std::string _name, std::vector<std::string> _dependencies) : name(_name), dependencies(_dependencies){}
    ~var()=default;

    inline std::vector<std::string> getDependencies() const{
        return dependencies;
    }
    inline std::string getName() const {return name;}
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

#include "tokenization.hpp"
#include "TokensToFunc.hpp"
#include <cstdlib>
#include <iostream>
#include <optional>
#include <string>

std::string tokenToC (Token token, std::optional<var> variable){

    switch (token.type) {
        case TokenType::exp :{
            variable->checkRange();
            hyperGeo expo ({.prefactor = 1., .top = {1.}, .bot={1.} , .Var = *variable, .ordreDeriv = 0});
            break;
        }
        case TokenType::log : return "log";

        case TokenType::float_lit : return token.value_or();

        case TokenType::Lpar : return "(";
        case TokenType::Lspar: return "[";
        case TokenType::Rpar : return ")";
        case TokenType::Rspar : return "]";

        case TokenType::add : return "+";
        case TokenType::sub : return "-";
        case TokenType::mult : return "*";
        case TokenType::div : return "/";
        case TokenType::pow : return "^";

        case TokenType::fact : return "!";

        case TokenType::variable : return token.value_or();

        case TokenType::Let : return "double ";
        case TokenType::comma : return ",";
        case TokenType::semi : return ";";
        case TokenType::equal : return "=";

    }
    std::cerr << "Error : could not convert token to C++\n";
    exit(EXIT_FAILURE);
}

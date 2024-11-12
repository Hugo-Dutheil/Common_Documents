#include "tokenization.hpp"
#include <string>

std::string tokenToC (Token token){

    switch (token.type) {
        case TokenType::exp : return "exp";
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
        case TokenType::semi : return ";";
        case TokenType::equal : return "=";

    }
}

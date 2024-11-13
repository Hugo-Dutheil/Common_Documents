#include "tokenization.hpp"
#include "TokensToFunc.hpp"
#include <cstdlib>
#include <optional>
#include <string>

std::string tokenToC (Token token, std::string variable = "NULL"){

    switch (token.type) {
        case TokenType::exp :{
            if (variable == "NULL") {
                std::cerr << "Error : expecting variable after function\n";
                exit(EXIT_FAILURE);
            }
            hyperGeo expo ({.a = "1", .b="1", .c="1", .var = variable});
            expo.printFunc();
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
        case TokenType::semi : return ";";
        case TokenType::equal : return "=";

    }
}

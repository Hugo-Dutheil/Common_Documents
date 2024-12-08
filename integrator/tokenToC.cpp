#include "node.hpp"
#include "tokenization.hpp"
#include "TokensToFunc.hpp"
#include <cstdlib>
#include <iostream>
#include <memory>
#include <optional>
#include <fstream>
#include <string>

std::string tokenToC (Token token, std::optional<var> variable){

    switch (token.type) {
        case TokenType::exp :{

            break;
        }
        case TokenType::log : return "CM::log"; break;

        case TokenType::float_lit : return token.value_or(); break;

        case TokenType::Lpar : return "("; break;
        case TokenType::Lspar: return "["; break;
        case TokenType::Rpar : return ")"; break;
        case TokenType::Rspar : return "]"; break;

        case TokenType::add : return "+";break;
        case TokenType::sub : return "-"; break;
        case TokenType::mult : return "*"; break;
        case TokenType::div : return "/"; break;
        case TokenType::pow : return "^"; break;

        case TokenType::fact : return "!"; break;

        case TokenType::variable : return token.value_or(); break;

        case TokenType::Let : return "double "; break;
        case TokenType::comma : return ","; break;
        case TokenType::semi : return ";\n"; break;
        case TokenType::equal : return " = "; break;

        default: std::cerr << "Error : could not write provided token\n";

    }
    std::cerr << "Error : could not convert token to C++\n";
    exit(EXIT_FAILURE);
}

std::string nodesToC(TokenNode* const root){
return "";
}


void declareVar (std::string const& inputFile, std::string const& identifier, std::unique_ptr<TokenNode> const root){
//   std::ofstream input;
//    input.open(inputFile);
//    input << "double " << identifier << " = ";
//    input << nodesToC(root.get()) << ";\n";
}

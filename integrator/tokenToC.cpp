#include "tokenToC.hpp"
#include "node.hpp"
#include "parser.hpp"
#include "tokenization.hpp"
#include "TokensToFunc.hpp"
#include "constants.hpp"
#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <memory>
#include <optional>
#include <fstream>
#include <string>
#include <utility>
#include <vector>
#include <span>

static unsigned int graphsMade = 0;

std::string tokenToC (Token const& token){

    switch (token.type) {

        case TokenType::exp : {
            Parser parser ({});
            return "CM::exp(" + nodesToC((parser.parse_expr(std::span<Token>(token.getExpr_or().data(), token.getExpr_or().size()))).get()) + ")";
        }

        case TokenType::expr : {
            Parser parser ({});
            return "(" + nodesToC((parser.parse_expr(std::span<Token>(token.getExpr_or().data(), token.getExpr_or().size()))).get()) + ")";
        }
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
        case TokenType::equal : return " = ";

        default: std::cerr << "Error : could not write provided token\n";

    }
    std::cerr << "Error : could not convert token to C++\n";
    exit(EXIT_FAILURE);
}

std::string nodesToC(Node* const root){
    std::string str("");
    if(root->Left() != nullptr){
        str += nodesToC(root->Left());
    }
    str += tokenToC(root->Data());
    if(root->Right() != nullptr){
        str += nodesToC(root->Right());
    }
    return str;
}



std::string declareVar (std::string const& identifier, std::unique_ptr<TokenNode> const root){
   return "double " + identifier + " = " + nodesToC(root.get()) + ";\n";
}

std::string printValue (std::unique_ptr<TokenNode> const toPrint){
    return "std::cout << " + nodesToC(toPrint.get()) + " << \"\\n\";\n";
}

std::string writeGraphing(std::unique_ptr<TokenNode> const root){
    graphsMade+=1;
    std::string str ("\nstd::ofstream_" + std::to_string(graphsMade) + "(\"graphing_"+ std::to_string(graphsMade) + ".txt\");\n");

}

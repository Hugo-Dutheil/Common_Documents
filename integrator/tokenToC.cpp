#include "tokenToC.hpp"
#include "node.hpp"
#include "parser.hpp"
#include "tokenization.hpp"
#include "TokensToFunc.hpp"
#include "constants.hpp"
#include <cstdlib>
#include <iostream>
#include <memory>
#include <optional>
#include <fstream>
#include <string>
#include <utility>
#include <vector>
#include <span>

std::string tokenToC (Token const& token){

    switch (token.type) {

        case TokenType::exp : {
            Parser parser ({}, std::string(OUTPUT_FILE) + std::string(CFILE_SUFFIX));
            return "CM::exp(" + nodesToC((parser.parse_expr(std::span<Token>(token.getExpr_or().data(), token.getExpr_or().size()))).get()) + ")";
        }

        case TokenType::expr : {
            Parser parser ({}, std::string(OUTPUT_FILE) + std::string(CFILE_SUFFIX));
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

std::string nodeToC (TokenNode* const node){
    return "Da big switch case over here";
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



void declareVar (std::ofstream& input, std::string const& identifier, std::unique_ptr<TokenNode> const root){
   input.open(std::string(OUTPUT_FILE) + std::string(CFILE_SUFFIX), std::ios::app);
   input << "double " << identifier << " = ";
   input << nodesToC(root.get()) << ";\n";
}

#include "node.hpp"
#include "tokenization.hpp"
#include "TokensToFunc.hpp"
#include <cstdlib>
#include <iostream>
#include <memory>
#include <optional>
#include <fstream>
#include <string>

std::string tokenToC (Token token){

    switch (token.type) {

        case TokenType::func : {

        }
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
        case TokenType::equal : return " = "; break;

        default: return "hehe";//std::cerr << "Error : could not write provided token\n";

    }
    std::cerr << "Error : could not convert token to C++\n";
    exit(EXIT_FAILURE);
}

std::string nodeToC (TokenNode* const node){
    return "Da big switch case over here";
}

std::string nodesToC(Node* const root){
    std::string str("");
    if(auto tokenNode = dynamic_cast<TokenNode*>(root)){

        if(root->Left() == nullptr && root->Right() == nullptr){
            return tokenToC(tokenNode->Data());
        }
        if(root->Left() != nullptr){
            str += nodesToC(root->Left());
        }
        str += tokenToC(tokenNode->Data());
        if(root->Right() != nullptr){
            str += nodesToC(root->Right());
        }
        return str;
    } else {
        std::cerr << "Error : could not cast Node* to TokenNode*\n";
        exit(EXIT_FAILURE);
    }
}


void declareVar (std::ofstream& input, std::string const& identifier, std::unique_ptr<TokenNode> const root){
   input << "double " << identifier << " = ";
   input << nodesToC(root.get()) << ";\n";
}

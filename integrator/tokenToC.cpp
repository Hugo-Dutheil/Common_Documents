#include "tokenToC.hpp"
#include "node.hpp"
#include "parser.hpp"
#include "tokenization.hpp"
#include "TokensToFunc.hpp"
#include "constants.hpp"
#include <algorithm>
#include <cstddef>
#include <cstdlib>
#include <iostream>
#include <memory>
#include <optional>
#include <fstream>
#include <string>
#include <utility>
#include <variant>
#include <vector>
#include <span>

static unsigned int graphsMade = 0;

std::string tokenToC (Token const& token){

    switch (token.type) {

        case TokenType::exp : {
            Parser parser ({});
            return "CM::exp(" + nodesToC((parser.parse(expression(std::vector<Token>(token.getExpr_or())))).get()) + ")";
        }

        case TokenType::expr : {
            Parser parser ({});
            return "("         + nodesToC((parser.parse(expression(std::vector<Token>(token.getExpr_or())))).get()) + ")";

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
        case TokenType::pow : return "pow(" + *(token.getExpr_or().at(0).value) + ", " + *(token.getExpr_or().at(1).value) + ")";

        case TokenType::fact : {
            Parser parser({});
            return "CM::fact(" + nodesToC((parser.parse(expression(std::vector<Token>(token.getExpr_or())))).get()) + ")";
        }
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

std::vector<Token> findVars(Node* const& root){
    std::vector<Token> vars ({});
    switch (root->getType()) {
        case nodeType::node : std::cerr << "Error : somehow managed to create a simple node, didn't know that was possible\n"; exit(EXIT_FAILURE);
        case nodeType::tokenNode : {
            TokenNode* root_cast = dynamic_cast<TokenNode*>(root);
            if(root_cast->Data().type == TokenType::variable) {
                vars.push_back(root->Data());
            }
            if(root_cast->Left() != nullptr){
                std::vector<Token> leftVars = findVars(root->Left());
                vars.insert(vars.end(), leftVars.begin(), leftVars.end());
            }
            if(root_cast->Right() != nullptr){
                std::vector<Token> rightVars = findVars(root->Right());
                vars.insert(vars.end(), rightVars.begin(), rightVars.end());
            }
            break;
        }
        case nodeType::funcNode : {
    //        FuncNode* root_cast = dynamic_cast<FuncNode*>(root);
    //        findVars(root_cast->Data().expr)
    //        vars.insert(vars.end(), )
    //        break;
        }
        default : std::cerr << "You messed reaaaaaaaal bad broski\n"; exit(EXIT_FAILURE);

    }
    if(root->Left() != nullptr){
        std::vector<Token> leftVars = (findVars(root->Left()));
        vars.insert(vars.end(), leftVars.begin(), leftVars.end());
    }
    if(root->Right() != nullptr){
        std::vector<Token> rightVars = (findVars(root->Right()));
        vars.insert(vars.end(), rightVars.begin(), rightVars.end());
    }
    return vars;
}



std::string declareVar (std::string const& identifier, std::unique_ptr<TokenNode> const root){
   return "double " + identifier + " = " + nodesToC(root.get()) + ";\n";
}

std::string printValue (std::unique_ptr<TokenNode> const toPrint){
    return "std::cout << " + nodesToC(toPrint.get()) + " << \"\\n\";\n";
}

std::string writeGraphing(std::unique_ptr<TokenNode> const root, std::vector<std::pair<std::string, std::array<double, 2>>> const& validVariables){
    graphsMade+=1;
    std::string str ("\nstd::ofstream_" + std::to_string(graphsMade) + "(\"graphing_"+ std::to_string(graphsMade) + ".txt\");\n");
    std::vector<Token> varsInExpr = findVars(root.get());
    sort( varsInExpr.begin(), varsInExpr.end() );
    varsInExpr.erase( unique( varsInExpr.begin(), varsInExpr.end() ), varsInExpr.end() );

    std::vector<std::string> varValidNames;
    for(const auto & var : validVariables){
        varValidNames.push_back(var.first);
    }
    std::vector<std::pair<std::string, std::array<double, 2>>> usedVars;
    for(const auto & var : varsInExpr){
        if(auto testedvar = std::find(varValidNames.begin(), varValidNames.end(), *var.value) != std::end(varValidNames)){
            usedVars.push_back(validVariables.at(testedvar));
        }
    }

}

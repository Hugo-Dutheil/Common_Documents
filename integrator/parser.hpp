#pragma once

#include"tokenization.hpp"
#include <span>
#include <cmath>
#include <cstddef>
#include <cstdlib>
#include <exception>
#include <fstream>
#include <iostream>
#include <memory>
#include <optional>
#include <sstream>
#include <stack>
#include <utility>
#include <vector>
#include "TokensToFunc.hpp"
#include "tokenToC.hpp"
#include "node.hpp"

struct NodeExpr {
    Token int_lit;
};
struct NodeFunction {
    NodeExpr expr;
};

class Parser {

private:
    std::vector<Token> m_tokens;
    size_t m_index = 0;
    TokenNode* rootNode = nullptr;
    std::vector<expression> exprs;
    std::vector<TokenNode*> rootNodes;
    expression* currentExpr;
    std::vector<var> varList;

    std::string outputfile;

    [[nodiscard]] inline std::optional<Token> peek(size_t ahead = 0) const {
        if(m_index+ahead >= currentExpr->tokenList.size()){return{};}
        return currentExpr->tokenList.at(m_index+ahead);
    }

    inline Token consume() {
        return currentExpr->tokenList.at(m_index++);
    }

    [[nodiscard]] inline std::optional<Token> previousToken(size_t const& before = 1) const {
        if (m_index-before >= 0) return currentExpr->tokenList.at(m_index - before);
        std::cerr << "Trying to access before 1st token\n";
        exit(EXIT_FAILURE);
    }


public:

    inline explicit Parser(std::vector<Token> tokens, std::string output) : m_tokens(std::move(tokens)), outputfile(output){
        currentExpr = new expression(m_tokens);
        seperateExpr();
        std::cout << exprs.size() << exprs.at(0).getTokens().size()<< exprs.at(1).getTokens().size() << std::endl;
        std::cout.flush();
        size_t tempExprsSize = exprs.size();
        for(size_t i(0); i < tempExprsSize; ++i){
            currentExpr = new expression(exprs.at(i));
            std::cout << currentExpr->getTokens().size() << " here\n";
            parseDeclaration();
        }
        for(size_t i(0); i < exprs.size(); ++i){
            currentExpr = new expression(exprs[i]);
            parseFunctions();
            parsePar(currentExpr->tokenList);
            rootNodes.push_back(new TokenNode(*parse_expr(currentExpr->tokenList)));
        }
        currentExpr = nullptr;
        delete currentExpr;


        std::cout << *rootNodes.at(1)->Right()->Right()->Left() << std::endl;

    };

    void seperateExpr (){
        std::cout << "Seperating expression\n";
        m_index = 0;
        std::vector<Token> tokenBuf;
        while(peek().has_value()){
            while(peek().value().type != TokenType::semi){
                tokenBuf.push_back(consume());
            }
            exprs.push_back(expression(tokenBuf));
            tokenBuf.clear();
            consume(); //consume the ;
        }
    }

    [[nodiscard]] std::optional<TokenNode> parse_expr (std::span<Token> const tokens) const {
        std::cout << "Parsing expression\n";
        std::cout.flush();
        size_t i = 0;
        while (i < tokens.size()) { // here I m reading through peek but peek is looking at the current expression and not the subspan, need to replace all the peek by manual .at() checks
            if (isoperator(tokens[i].type)) {
                std::cout << "just created a new node !\n";
                TokenNode root(tokens[i]);
                std::cout << "Containing operator : " << static_cast<int>(tokens[i].type) << std::endl;

                if (i == 0 || i == tokens.size() - 1) {
                    std::cerr << "Error: operator all alone (just like you)\n";
                    std::cerr.flush();
                    exit(EXIT_FAILURE);
                } else if (i == 1) {
                    std::cout << "Operator on the edge, filling out left child\n";
                    std::cout.flush();
                    root.setLeft(new TokenNode(tokens[0]));
                    root.setRight(new TokenNode(*parse_expr(tokens.subspan(i + 1))));
                    return root;
                } else if (i == tokens.size() - 2) {
                    std::cout << "Operator on the edge, filling out right child\n";
                    std::cout.flush();
                    root.setRight(new TokenNode(tokens[i + 1]));
                    root.setLeft(new TokenNode(*parse_expr(tokens.subspan(0, i))));
                    return root;
                } else {
                    std::cout << "Simply parsing the subspans\n";
                    std::cout.flush();
                    root.setLeft(new TokenNode(*parse_expr(tokens.subspan(0, i))));
                    root.setRight(new TokenNode(*parse_expr(tokens.subspan(i + 1))));
                    return root;
                }
            }
            i++;
        }
        return {};
    }


    void parsePar (std::vector<Token>& tokens){
        std::cout << "Parsing parenthesis\n";
        std::cout.flush();
        for (size_t i(0); i < tokens.size(); ++i) {
            if (tokens.at(i).type == TokenType::Lpar){
                unsigned short int parCounter = 1;
                size_t j  = i+1;
                while(j < tokens.size()){
                    std::cout << "I was called\n";
                    if(tokens.at(j).type == TokenType::Lpar){parCounter +=1;}
                    else if(tokens.at(j).type == TokenType::Rpar){parCounter -=1;}
                    if(parCounter == 0){break;}
                    ++j;
                }
                std::cout << "J = " << j << " " << i << " and the size of tokens = " << tokens.size() << std::endl;
                std::vector<Token> subBuff(tokens.begin()+i +1, tokens.begin()+j -1);
                std::cout << "Left token = " << static_cast<int>(tokens.at(i).type) << "\n Right one = " << static_cast<int>(tokens.at(j).type) << std::endl;
                tokens.erase(tokens.begin()+ i, tokens.begin()+j+1);
                tokens.insert(tokens.begin()+i, Token({.type = TokenType::expr, .expr = new std::vector<Token>(subBuff)}));
                parsePar(subBuff);
            }
        }
    }

    void parseFunctions (){
        std::cout << "Parsing functions\n";
        std::cout.flush();
        m_index = currentExpr->tokenList.size()-1;
        while(m_index!= 0){
            if(peek().has_value() && isFunc(peek().value().type)){
                size_t startFunc = m_index;
                TokenType type = consume().type; // consuming the function token
                expect(TokenType::Lspar);
                std::vector<Token> expr;
                unsigned short int parCounter = 1;
                while(peek().has_value()){
                    if (peek().value().type == TokenType::Lspar) {
                        parCounter += 1;
                        consume();
                    } else if (peek().value().type == TokenType::Rspar) parCounter -=1;
                    if (parCounter == 0) break;
                    else{
                        expr.push_back(consume());
                    }
                }
                expect(TokenType::Rspar);
                currentExpr->tokenList.erase(currentExpr->tokenList.begin()+startFunc, currentExpr->tokenList.begin()+m_index);
                currentExpr->tokenList.insert( currentExpr->tokenList.begin()+startFunc, Token({.type = type, .expr = new std::vector<Token>(expr)}));
                m_index = startFunc;
            }
            --m_index;
        }
    }

    void parseDeclaration(){
        m_index = 0;
        if (peek().has_value() && peek().value().type == TokenType::Let){
            consume(); //consume the 'Let'
            std::string name = expect(TokenType::variable).value_or();
            expect(TokenType::equal);
            std::vector<Token> val;
            while(peek().has_value()){
                val.push_back(consume());
            }
            expression* expr = new expression(val);
            exprs.push_back(*expr);
            var NewVar (name, expr);
            varList.push_back(NewVar);
        }
    }

    // void parseDerivation(){
    //     expect(TokenType::Lspar);
    // }

    // void parseValue(){}
    // void openSubBuffer(){}
    // void parseOperator(){
    //     if (previousToken().has_value() && (previousToken().value().type == TokenType::variable ||
    //                                         previousToken().value().type == TokenType::float_lit)){
    //         Token Operator = consume();
    //         expect({TokenType::float_lit, TokenType::variable});
    //     }
    //     parse_expr();
    // }
    // void parseVariable(){
    //     if (!peek().has_value()){
    //         std::cerr << "Error : variable has no value\n";
    //         exit(EXIT_FAILURE);
    //     }
    //     for (auto& variables : variableList) {
    //             if(peek().value().value == variables.first) {
    //                 if(variables.second){
    //                     consume(); continue;
    //                 } else {
    //                     if (previousToken().value().type == TokenType::equal && previousToken(2).value().type == TokenType::Let){
    //                         variables.second = true;
    //                         consume(); continue;
    //                 }
    //             }
    //         }
    //     }
    //     parse_expr();
    // }
    // void parseDeclaration(){
    //     expect(TokenType::equal);
    //     if(peek().has_value()){
    //         switch (peek().value().type) {
    //             case TokenType::float_lit : {
    //                 var newVar(expression(consume()));
    //             }
    //             case TokenType::Lspar : {
    //                 expect(TokenType::float_lit);
    //                 expect(TokenType::comma);
    //                 expect(TokenType::float_lit);
    //                 expect(TokenType::Rspar);
    //             }
    //             default: parse_expr();
    //         }
    //     }
    // }
    // void parseEndExpr(){}
    // void parseAssignment(){}

    // void parseFunction(){
    //     Token funcToken = consume();

    //     expect(TokenType::Lpar);
    //     parse_expr();
    //     expect(TokenType::Rpar);
    // }

    inline Token expect(TokenType type) {
        if(!peek().has_value() || peek().value().type != type) {
            std::cerr << "Error : not expecting : "  << static_cast<int>(m_tokens.at(m_index).type) << " (was expecting " << static_cast<int>(type) << ")" << std::endl;
            exit(EXIT_FAILURE);
        }
        return consume();
    }

    void expect(std::vector<TokenType> types) {
        for (auto type : types){
            if(peek().has_value() && peek().value().type == type) {
                consume();
                break;
            }
        }
        std::cerr << "Error : expecting another type\n";
        exit(EXIT_FAILURE);
    }

    inline bool isoperator(TokenType const& token) const{
        return token==TokenType::add || token==TokenType::sub || token==TokenType::mult || token==TokenType::div ||
        token==TokenType::pow;
    }

    inline bool isFunc(TokenType const& token) const{
        return  token==TokenType::log || token==TokenType::exp;
    }

};

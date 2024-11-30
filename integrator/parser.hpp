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

struct NodeOpenSubExpr {
    std::optional<Token> Lspar;
    std::optional<Token> Lpar;
};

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
    std::string outputfile;
    std::vector<expression> expressions = {};
    expression* currentExpr = nullptr;

    [[nodiscard]] inline std::optional<Token> peek(size_t ahead = 0) const {
        if(m_index+ahead >= m_tokens.size()){return{};}
        return m_tokens.at(m_index+ahead);
    }

    inline Token consume() {
        return m_tokens.at(m_index++);
    }

    [[nodiscard]] inline std::optional<Token> previousToken(size_t const& before = 1) const {
        if (m_index-before >= 0) return m_tokens.at(m_index - before);
        std::cerr << "Trying to access before 1st token\n";
        exit(EXIT_FAILURE);
    }


public:

    inline explicit Parser(std::vector<Token> tokens, std::string output) : m_tokens(std::move(tokens)), outputfile(output){
        seperateExpressions(m_tokens);
        parse_expr(m_tokens);
    };

    // [[nodiscard]] std::optional<TokenNode> parse_expr (std::span<Token> const tokens) const {
    //     size_t i(0);
    //     while(i < tokens.size()){
    //         if(isoperator(peek(i).value().type)){
    //             TokenNode root(tokens[i]);
    //             const int max = tokens.size();
    //             switch (i) {
    //                 case 0 :
    //                 case max-1 : std::cerr << "Error : operator all alone (just like you)\n"; exit(EXIT_FAILURE);

    //                 case 1 : root.setLeft(TokenNode(tokens[0]));
    //                 root.setRight(*parse_expr(tokens.subspan(i+1)));continue;

    //                 case (max-2) : root.setRight(TokenNode(tokens[i+1]));
    //                 root.setLeft(*parse_expr(tokens.subspan(0,i-1)));continue;

    //                 default : {
    //                     root.setLeft(*parse_expr(tokens.subspan(0,i-1)));
    //                     root.setRight(*parse_expr(tokens.subspan(i+1)));
    //                 }
    //             }
    //         }
    //         i++;
    //     }
    //     return {};
    // }

    [[nodiscard]] std::optional<TokenNode> parse_expr (std::span<Token> const tokens) const {
        size_t i = 0;
        while (i < tokens.size()) {
            if (isoperator(peek(i).value().type)) {
                std::cout << "just created a new node !\n";
                TokenNode root(tokens[i]);

                if (i == 0 || i == tokens.size() - 1) {
                    std::cerr << "Error: operator all alone (just like you)\n";
                    exit(EXIT_FAILURE);
                } else if (i == 1) {
                    root.setLeft(TokenNode(tokens[0]));
                    root.setRight(*parse_expr(tokens.subspan(i + 1)));
                    return root;
                } else if (i == tokens.size() - 2) {
                    root.setRight(TokenNode(tokens[i + 1]));
                    root.setLeft(*parse_expr(tokens.subspan(0, i)));
                    return root;
                } else {
                    root.setLeft(*parse_expr(tokens.subspan(0, i)));
                    root.setRight(*parse_expr(tokens.subspan(i + 1)));
                    return root;
                }
            }
            i++;
        }
        return {};
    }


    void seperateExpressions (std::vector<Token>& tokens){
        for (size_t i(0); i < tokens.size(); ++i) {
            if (tokens.at(i).type == TokenType::Lpar){
                std::stack<TokenType> parStack;
                parStack.push(TokenType::Lpar);
                size_t j  = i+1;
                while(j < tokens.size() && !parStack.empty()){
                    switch (tokens.at(j).type){
                        case TokenType::Lpar : parStack.push(TokenType::Lpar); break;
                        case TokenType::Rpar : parStack.pop(); break;
                        default: break;
                    }
                    ++j;
                }
                std::vector<Token> subBuff(tokens.begin()+i, tokens.begin()+j);
                tokens.insert(tokens.begin()+j, Token({.type = TokenType::expr, .expr = new std::vector<Token>(subBuff)}));
                tokens.erase(tokens.begin()+ i, tokens.begin()+j);
                seperateExpressions(subBuff);
            }
        }
    }

    void parseFunctions (){
        m_index = m_tokens.size()-1;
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
                    } else if (peek().value().type == TokenType::Rspar) parCounter -=1;
                    if (parCounter == 0) break;
                    else{
                        expr.push_back(consume());
                    }
                }
                expect(TokenType::Rspar);
                m_tokens.erase(m_tokens.begin()+startFunc, m_tokens.begin()+m_index);
                m_tokens.insert( m_tokens.begin()+startFunc, Token({.type = type, .expr = new std::vector<Token>(expr)}));
            }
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

    inline void expect(TokenType type) {
        if(!peek().has_value() || peek().value().type != type) {
            std::cerr << "Error : not expecting : "  << static_cast<int>(m_tokens.at(m_index).type) << " (was expecting " << static_cast<int>(type) << std::endl;
            exit(EXIT_FAILURE);
        }
        consume();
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
        token==TokenType::fact || token==TokenType::pow;
    }

    inline bool isFunc(TokenType const& token) const{
        return  token==TokenType::log || token==TokenType::exp;
    }

};

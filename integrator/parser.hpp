#pragma once

#include"tokenization.hpp"
#include <cstddef>
#include <cstdlib>
#include <exception>
#include <fstream>
#include <iostream>
#include <optional>
#include <sstream>
#include <vector>
#include "TokensToFunc.hpp"
#include "tokenToC.hpp"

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

    [[nodiscard]] inline std::optional<Token> peek(size_t ahead = 1) const {
        if (m_index + ahead > m_tokens.size()) return{};
        else {
            return m_tokens.at(m_index);
        }
    }

    inline Token consume() {
        std::ofstream output;
        output.open(outputfile);
        output << tokenToC(peek().value());
        output.close();
        return m_tokens.at(m_index++);
    }

    [[nodiscard]] inline std::optional<Token> previousToken(size_t const& before = 1) const {
        if (m_index-before >= 0) return m_tokens.at(m_index - before);
        std::cerr << "Trying to access before 1st token\n";
        exit(EXIT_FAILURE);
    }


public:

    inline explicit Parser(std::vector<Token> tokens, std::string output) : m_tokens(std::move(tokens)), outputfile(output){};

    void parse_expr (){
        if (peek().has_value()) {
            switch (peek().value().type) {
                case TokenType::exp :
                case TokenType::log : parseFunction(); break;

                case TokenType::float_lit : parseValue(); break;

                case TokenType::Lpar :
                case TokenType::Lspar: openSubBuffer(); break;

                case TokenType::add :
                case TokenType::sub :
                case TokenType::mult :
                case TokenType::div :
                case TokenType::pow : parseOperator(); break;

                case TokenType::fact :

                case TokenType::variable : parseVariable(); break;

                case TokenType::Rpar :
                case TokenType::Rspar : break;

                case TokenType::Let : parseDeclaration(); break;
                case TokenType::semi : parseEndExpr(); break;

                case TokenType::equal :  std::cerr << "Error : Expecting an object to declare before '='\n"; exit(EXIT_FAILURE);
            }
        }
    }

    void parseValue(){}
    void openSubBuffer(){}
    void parseOperator(){
        if (previousToken().has_value() && (previousToken().value().type == TokenType::variable ||
                                            previousToken().value().type == TokenType::float_lit)){
            Token Operator = consume();
            expect({TokenType::float_lit, TokenType::variable});
        }
        parse_expr();
    }
    void parseVariable(){
        if (!peek().has_value()){
            std::cerr << "Error : variable has no value\n";
            exit(EXIT_FAILURE);
        }
        for (auto& variables : variableList) {
                if(peek().value().value == variables.first) {
                    if(variables.second){
                        consume(); continue;
                    } else {
                        if (previousToken().value().type == TokenType::equal && previousToken(2).value().type == TokenType::Let){
                            variables.second = true;
                            consume(); continue;
                    }
                }
            }
        }

    }
    void parseDeclaration(){
        expect(TokenType::equal);
        if(peek().has_value()){
            switch (peek().value().type) {
                case TokenType::float_lit : {
                    std::stringstream ss(*peek().value().value);
                    double val;
                    ss >> val;
                    var newVar(val);
                }


                /*

               STOPPED HERE WHERE I WAS LISTING HOW TO DECLARE A VARIABLE WITH
               EITHER A VALUE, A RANGE OF VALUES, OR AN EXPRESSION






                */


            }
        }
    }
    void parseEndExpr(){}
    void parseAssignment(){}

    void parseFunction(){
        Token funcToken = consume();

        expect(TokenType::Lpar);
        parse_expr();
        expect(TokenType::Rpar);
    }

    void expect(TokenType type) {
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

    }

};

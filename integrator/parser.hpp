#pragma once

#include"tokenization.hpp"
#include <cstddef>
#include <cstdlib>
#include <exception>
#include <iostream>
#include <optional>
#include <vector>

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

    [[nodiscard]] inline std::optional<Token> peek(size_t ahead = 1) const {
        if (m_index + ahead > m_tokens.size()) return{};
        else {
            return m_tokens.at(m_index);
        }
    }

    inline Token consume() {
        return m_tokens.at(m_index++);
    }


public:

    inline explicit Parser(std::vector<Token> tokens) : m_tokens(std::move(tokens)){};

    void parse_expr (){
        if (peek().has_value()) {
            switch (peek().value().type) {
                case TokenType::exp :
                case TokenType::log : parseFunction(); break;

                case TokenType::int_lit :
                case TokenType::float_lit : parseValue(peek().value()); break;

                case TokenType::Lpar :
                case TokenType::Lspar: openSubBuffer(peek().value()); break;

                case TokenType::add :
                case TokenType::sub :
                case TokenType::mult :
                case TokenType::div :
                case TokenType::pow : parseOperator(peek().value()); break;
            }
        }
    }

    void parseValue(Token const& value){}
    void openSubBuffer(Token const& openingStatement){}
    void parseOperator(Token const& Operator){}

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

};

#pragma once

#include"tokenization.hpp"
#include <cstddef>
#include <cstdlib>
#include <exception>
#include <fstream>
#include <iostream>
#include <optional>
#include <sstream>
#include <variant>
#include <vector>

struct NodeExprFloatLit {
    Token float_lit;
};

struct NodeExprIdentifier {
    Token identifier;
};

struct NodeExpr {
    std::variant<NodeExprFloatLit, NodeExprIdentifier> var;
};

struct NodeStmtLet {
    Token ident;
    NodeExpr expr;
};

struct NodeStmtFunc {
    NodeExpr expr;
    TokenType type;
};

struct NodeStmt {
    std::variant<NodeStmtLet, NodeStmtFunc> stmt;
};

struct NodeProg {
std::vector<NodeStmt> stmts;
};



class Parser {

private:
    std::vector<Token> m_tokens;
    size_t m_index = 0;

    [[nodiscard]] inline std::optional<Token> peek(size_t offset = 0) const {
        if (m_index + offset >= m_tokens.size()) return{};
        return m_tokens.at(m_index + offset);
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

    inline explicit Parser(std::vector<Token> tokens, std::string output) : m_tokens(std::move(tokens)){
    };

    std::optional<NodeExpr> parse_expr (){
        if(peek().has_value() && peek().value().type == TokenType::float_lit){
            return NodeExpr {.var = NodeExprFloatLit{.float_lit = consume()}};
        } else if (peek().has_value() && peek().value().type == TokenType::variable){
            return NodeExpr {.var = NodeExprIdentifier{.identifier = consume()}};
        } else {return {};}
    }

    std::optional<NodeStmt> parse_stmt(){
        if(peek().has_value() && peek().value().type == TokenType::exp){
            consume();
            expect(TokenType::Lpar);
            NodeStmtFunc stmt_func({.type = TokenType::exp});
            if(auto node_expr = parse_expr()){
                stmt_func.expr = node_expr.value();
            } else {
                std::cerr << "Error : expecting statement in function\n";
                exit(EXIT_FAILURE);
            }
            expect(TokenType::Rpar);
            return NodeStmt {.stmt = stmt_func};
        } else if (peek().has_value() && peek().value().type == TokenType::Let){
            consume();
            NodeStmtLet stmt_let = {.ident = expect(TokenType::variable)};
            expect(TokenType::equal);
            if(auto expr = parse_expr()){
                stmt_let.expr = expr.value();
            }
            else {
                std::cerr << "Error : Not a valide expression for assignment\n" ;
                exit(EXIT_FAILURE);
            }
            expect(TokenType::semi);
            return NodeStmt{.stmt = stmt_let};
        }
        return {};
    }

    std::optional<NodeProg> parse_prog(){
        NodeProg prog;
        while (peek().has_value()) {
            if(auto stmt = parse_stmt()){
                prog.stmts.push_back(stmt.value());
            } else {
                std::cerr << "Error : Invalid Statement\n";
                exit(EXIT_FAILURE);
            }
        }
    }

    inline Token expect(TokenType type) {
        if(!peek().has_value() || peek().value().type != type) {
            std::cerr << "Error : not expecting : "  << static_cast<int>(m_tokens.at(m_index).type) << " (was expecting " << static_cast<int>(type) << std::endl;
            exit(EXIT_FAILURE);
        }
        return consume();
    }

    Token expect(std::vector<TokenType> types) {
        for (auto type : types){
            if(peek().has_value() && peek().value().type == type) {
                return consume();
            }
        }
        std::cerr << "Error : expecting another type\n";
        exit(EXIT_FAILURE);
    }

};

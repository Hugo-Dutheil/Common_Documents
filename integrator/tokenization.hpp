#pragma once

#include <cctype>
#include <cstddef>
#include <cstdlib>
#include <cwctype>
#include <iostream>
#include <optional>
#include <string>
#include <utility>
#include <vector>
#include <fstream>


//                      0     1     2     3     4      5    6   7       8         9     10      11     12   13     14  15   16   17    18     19     20   21
enum class TokenType {func, expr, Deriv, col, comma, semi, Let, exp, float_lit, Lpar, Rpar, variable, log, mult, add, sub, div, pow, equal, Lspar, Rspar, fact, print};

struct Token {
    TokenType type;
    std::optional<std::string> value;
    std::optional<std::vector<Token>*> expr;
    std::string value_or() const {
        if (value.has_value()) {
            return *value;
        }
        std::cerr << "Error : Trying to retreive non-existant value\n";
        exit(EXIT_FAILURE);
    }
    std::vector<Token> getExpr_or() const {
        if(expr.has_value()){
            return *(*expr);
        }
        std::cerr << "Error : Trying to retrieve non-existant expression\n";
        exit(EXIT_FAILURE);
    }
};

class Tokenizer {

private:
    std::string m_src;
    size_t m_index = 0;
    bool isAVariable=false;
    std::vector<std::pair<std::string, bool>> variableList;

    [[nodiscard]] inline std::optional<char> peek(size_t ahead = 1) const {
        if (m_index + ahead > m_src.length()) return{};
        else {
            return m_src.at(m_index);
        }
    }

    inline char consume() {
        std::cout << "New char " << m_src.at(m_index) << std::endl;
       return m_src.at(m_index++);
    }

public:
    inline Tokenizer(const std::string src) : m_src(src){}

    inline std::vector<Token> tokenize() {
        std::vector<Token> tokens;
        std::string buffer ("");
        unsigned int subBuffersOpen = 0;

        while(peek().has_value()){
            isAVariable = false;
            if(std::isalpha(peek().value())){
                buffer.push_back(consume());
                while (peek().has_value() && std::isalnum(peek().value())) {
                    buffer.push_back(consume());
                }
                if (buffer == "exp"){
                    std::cout << "New exp token!" << m_index << std::endl;
                    tokens.push_back({.type = TokenType::exp});
                    buffer.clear();
                    continue;
                } else if (buffer == "log"){
                    tokens.push_back({.type = TokenType::log});
                    buffer.clear();
                } else if (buffer == "Let"){
                    tokens.push_back({.type = TokenType::Let});
                    buffer.clear();
                } else if (!tokens.empty() && tokens.back().type == TokenType::Let) {
                    tokens.push_back({.type = TokenType::variable, .value = buffer});
                    std::pair<std::string,bool> newVar(buffer, false);
                    variableList.push_back(newVar);
                    buffer.clear();
                } else if (buffer == "D"){
                    tokens.push_back({.type = TokenType::Deriv});
                    buffer.clear();
                } else if (buffer == "print"){
                    tokens.push_back({.type = TokenType::print});
                    buffer.clear();
                } else {
                    for (auto const& variable : variableList){
                        if (buffer == variable.first) {
                            tokens.push_back({.type = TokenType::variable, .value = buffer});
                            isAVariable = true;
                            std::cout << "Just found a variable (" << buffer <<")!\n";
                            continue;
                        }
                    }
                    if (!isAVariable){
                        std::cerr << "Not a valid word" << std::endl;
                        exit(EXIT_FAILURE);
                    }
                    buffer.clear();
                }
            }
            else if(std::isdigit(peek().value())) {
                buffer.push_back(consume());
                while(peek().has_value() && std::isdigit(peek().value())){
                    buffer.push_back(consume());
                }
                std::cout << "New number added! " << m_index << std::endl;
                tokens.push_back({.type = TokenType::float_lit, .value = buffer});
                buffer.clear();
            }
            else if (std::iswspace(peek().value()) || std::isspace(peek().value())){
                consume();
                continue;
            }
            else if (std::ispunct(peek().value())) {
                buffer.push_back(consume());
                if (buffer == "(") {
                    tokens.push_back({.type = TokenType::Lpar});
                }
                else if (buffer == ")"){
                    tokens.push_back({.type = TokenType::Rpar});
                } else if (buffer == "+"){
                    tokens.push_back({.type = TokenType::add});
                } else if (buffer == "-") {
                    tokens.push_back({.type = TokenType::sub});
                } else if (buffer == "*") {
                    tokens.push_back({.type = TokenType::mult});
                } else if (buffer == "/") {
                    tokens.push_back({.type = TokenType::div});
                } else if (buffer == "[") {
                    tokens.push_back({.type = TokenType::Lspar});
                } else if (buffer == "]") {
                    tokens.push_back({.type = TokenType::Rspar});
                } else if (buffer == "^") {
                    tokens.push_back({.type = TokenType::pow});
                } else if (buffer == "!"){
                    tokens.push_back({.type = TokenType::fact});
                } else if (buffer == ";") {
                    tokens.push_back({.type = TokenType::semi});
                } else if (buffer == "=") {
                    tokens.push_back({.type = TokenType::equal});
                } else if (buffer == ",") {
                    tokens.push_back({.type = TokenType::comma});
                } else if (buffer == ":") {
                    tokens.push_back({.type = TokenType::col});
                } else {
                    std::cerr << "Error : Not a valid punctuation" << std::endl;
                    exit(EXIT_FAILURE);
                }
                buffer.clear();
            }
            else {
                std::cerr << "Error : Not a valid input" << std::endl;
                exit(EXIT_FAILURE);
            }
        }


        // for(size_t i = 0; i < str.length(); i++) {
        //     char c = str.at(i);
        //     if (std::isalpha(c)){
        //         buffer.push_back(c);
        //         i++;
        //         while(std::isalnum(str.at(i))){
        //             buffer.push_back(str.at(i));
        //             i++;
        //         }
        //         i--;
        //         if (buffer == "exp") {
        //             tokens.push_back({.type = TokenType::exp});
        //             buffer.clear();
        //             continue;
        //         } else {
        //             std::cerr << "Not a valid word" << endl;
        //             exit(EXIT_FAILURE);
        //         }
        //     }

        //     else if(std::isspace(c)){
        //         continue;
        //     }

        //     else if(std::isdigit(c)){
        //         buffer.push_back(c);
        //         i++;
        //         while(std::isdigit(str.at(i))){
        //             buffer.push_back(str.at(i));
        //             i++;
        //         }
        //         i--;
        //         tokens.push_back({.type = TokenType::int_lit, .value = buffer});
        //         buffer.clear();
        //     }
        //     else if(std::ispunct(c)){
        //         buffer.push_back(c);
        //         if(buffer == "("){
        //             tokens.push_back({.type = TokenType::Lpar});
        //         }
        //         else if (buffer == ")"){
        //             tokens.push_back({.type = TokenType::Rpar});
        //         } else {
        //             std::cerr << "Not a valid punctuation" << endl;
        //             exit(EXIT_FAILURE);
        //         }
        //         buffer.clear();
        //     }
        //     else {
        //         std::cerr << "Not a valid input" << endl;
        //         exit(EXIT_FAILURE);
        //     }
        //}
        std::cout << tokens.size() << std::endl;
        for (Token token :tokens){
            std::cout << static_cast<typename std::underlying_type<TokenType>::type>(token.type) << std::endl;
        }

        return tokens;
    }

};

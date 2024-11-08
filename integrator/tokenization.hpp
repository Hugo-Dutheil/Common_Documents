#pragma once

#include <cctype>
#include <cstddef>
#include <cstdlib>
#include <iostream>
#include <optional>
#include <string>
#include <vector>



enum class TokenType { exp, int_lit, Lpar, Rpar};

struct Token {
    TokenType type;
    std::optional<std::string> value;
};

class Tokenizer {

private:
    const std::string m_src;
    size_t m_index;

    [[nodiscard]] std::optional<char> peek(size_t ahead = 1) const {
        if (m_index + ahead >= m_src.length()) return{};
        else {
            return m_src.at(m_index);
        }
    }

    char consume(){
       return m_src.at(m_index++);
    }

public:
    inline Tokenizer(const std::string src) : m_src(src){}

    std::vector<Token>tokenize(const std::string str){
        std::vector<Token> tokens;
        std::string buffer ("");

        while(peek().has_value()){
            if(std::isalpha(peek().value())){
                buffer.push_back(consume());
                while (peek().has_value() && std::isalnum(peek().value())) {
                    buffer.push_back(consume());
                }
                if (buffer == "exp"){
                    tokens.push_back({.type = TokenType::exp});
                    tokens.clear();
                    continue;
                } else {
                    std::cerr << "Not a valid word" << std::endl;
                    exit(EXIT_FAILURE);
                }
            }
            else if(std::isdigit(peek().value())) {
                buffer.push_back(consume());
                while(peek().has_value() && std::isdigit(peek().value())){
                    buffer.push_back(consume());
                }
                tokens.push_back({.type = TokenType::int_lit, .value = buffer});
                buffer.clear();
            }
            else if (std::ispunct(peek().value()) {
                buffer.push_back(consume());
                                //stopped here
            }
        }


        for(size_t i = 0; i < str.length(); i++) {
            char c = str.at(i);
            if (std::isalpha(c)){
                buffer.push_back(c);
                i++;
                while(std::isalnum(str.at(i))){
                    buffer.push_back(str.at(i));
                    i++;
                }
                i--;
                if (buffer == "exp") {
                    tokens.push_back({.type = TokenType::exp});
                    buffer.clear();
                    continue;
                } else {
                    std::cerr << "Not a valid word" << endl;
                    exit(EXIT_FAILURE);
                }
            }

            else if(std::isspace(c)){
                continue;
            }

            else if(std::isdigit(c)){
                buffer.push_back(c);
                i++;
                while(std::isdigit(str.at(i))){
                    buffer.push_back(str.at(i));
                    i++;
                }
                i--;
                tokens.push_back({.type = TokenType::int_lit, .value = buffer});
                buffer.clear();
            }
            else if(std::ispunct(c)){
                buffer.push_back(c);
                if(buffer == "("){
                    tokens.push_back({.type = TokenType::Lpar});
                }
                else if (buffer == ")"){
                    tokens.push_back({.type = TokenType::Rpar});
                } else {
                    std::cerr << "Not a valid punctuation" << endl;
                    exit(EXIT_FAILURE);
                }
                buffer.clear();
            }
            else {
                std::cerr << "Not a valid input" << endl;
                exit(EXIT_FAILURE);
            }
        }

        for (Token token :tokens){
            std::cout << static_cast<typename std::underlying_type<TokenType>::type>(token.type) << endl;
        }

        return tokens;
    }

};

#pragma once

#include "constants.hpp"
#include"tokenization.hpp"
#include <algorithm>
#include <array>
#include <csignal>
#include <fstream>
#include <ostream>
#include <span>
#include <cmath>
#include <cstddef>
#include <cstdlib>
#include <iostream>
#include <memory>
#include <optional>
#include <sstream>
#include <string>
#include <utility>
#include <vector>
#include "TokensToFunc.hpp"
#include "tokenToC.hpp"
#include "node.hpp"
#include <array>


class FinalExpr {
protected :
    std::unique_ptr<TokenNode> root;
public:
    explicit FinalExpr(std::unique_ptr<TokenNode> _root) :
    root(std::move(_root)) {}
    [[nodiscard]] inline TokenNode* getRoot() const {return root.get();}
};

class Parser {

private:
    std::vector<Token> m_tokens;
    size_t m_index = 0;
    std::vector<expression> exprs;
    std::vector<std::unique_ptr<TokenNode>> rootNodes;
    expression* currentExpr;
    std::vector<var> varList;
    std::vector<FinalExpr*> finalExpr;
    std::string outputString;
    std::vector<std::pair<std::string, std::array<double, 2>>> varRanges;
    std::string rangeDeclarationStr;
    std::string headStr;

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

    [[nodiscard]]  std::optional<std::unique_ptr<TokenNode>> createNodeFromOp (std::span<Token> const tokens, std::vector<TokenType> const& operators) const{
        size_t i = 0;
        std::cout << "Tokens size = " << tokens.size() << std::endl;
        while (i < tokens.size()) { // here I m reading through peek but peek is looking at the current expression and not the subspan, need to replace all the peek by manual .at() checks
            //std::cout << "i = " << i << " and the span size is " << tokens.size() << " \n the evaluation yields : " << (i < tokens.size()) << std::endl;
            for (auto const& op : operators){
                if (tokens[i].type == op) {
                    std::cout << "just created a new node !\n";
                    auto root = std::make_unique<TokenNode>(tokens[i]);
                    std::cout << "Containing operator : " << static_cast<int>(tokens[i].type) << std::endl;

                    if ((i == 0 || i == tokens.size() - 1) && op != TokenType::sub) { // add a negative number check
                        std::cerr << "Error: operator all alone (just like you)\n";
                        std::cerr.flush();
                        exit(EXIT_FAILURE);
                    } else {
                        std::cout << "Simply parsing the subspans\n";
                        std::cout.flush();
                        root->setLeft(parse_expr(tokens.subspan(0,i)));
                        root->setRight(parse_expr(tokens.subspan(i + 1)));
                        return root;
                    }
                }
            }
        i++;
        }
        return {};

    }



    size_t findRange(){
        size_t counter(0);
        m_index = 0;
        std::cout << exprs.size() << std::endl;
        currentExpr = new expression(exprs.at(0));
        while (peek().has_value() && peek().value().type == TokenType::Lspar) {

            expect(TokenType::Lspar);
            std::string identifier = expect(TokenType::variable).value_or();
            expect(TokenType::comma);
            double beginRange = std::stof(*expect(TokenType::float_lit).value);
            expect(TokenType::col);
            double endRange = std::stof(*expect(TokenType::float_lit).value);
            expect(TokenType::Rspar);
            varRanges.push_back({identifier, {beginRange, endRange}});
            ++counter;
            delete currentExpr;
            currentExpr = new expression(exprs.at(counter));
            std::cout << "Found a new variable with declared range :" << counter << std::endl;
            if(peek().has_value()) {
                std::cerr << "Error : not expecting anything after range delcaration\n";
                exit(EXIT_FAILURE);
            }

            std::string toWrite = "std::array<double, ";
            toWrite +=   std::to_string(Npoints);
            toWrite += "> ";
            toWrite += identifier;
            toWrite += " {";
            for(int i (0); i < Npoints; ++i){
                if(i > 0) toWrite +=", ";
                toWrite+= std::to_string(beginRange + i*(endRange -beginRange)/(Npoints-1));
            }
            toWrite +="};\n";
            rangeDeclarationStr += toWrite;
            m_index = 0;
        }
        delete currentExpr;
        return counter;
    }

    std::string parseGraphing (){
        if(peek().has_value() && peek().value().type == TokenType::graph){
            consume(); // consume the graph token
            expect(TokenType::Lspar);
            short unsigned  int parCounter = 1;
            std::vector<Token> buffer;

            do {
                if (peek().value().type == TokenType::Rspar) --parCounter;
                if (peek().value().type == TokenType::Lspar) ++parCounter;
                if(parCounter > 0) buffer.push_back(consume());
            } while (peek().has_value() && parCounter > 0);
            expect(TokenType::Rspar); // check that it exists with the parCounter being reached at 0 and not because we ran out of tokens
            writeGraphing(parse_expr(buffer));
        }
    }

    void parsePower() {

        std::cout << "Parsing powers " << currentExpr->tokenList.size() << std::endl;
        std::cout.flush();
        m_index = currentExpr->tokenList.size()-1;
        std::cout << m_index << std::endl;
        do{
            if(peek().has_value() && peek().value().type == TokenType::pow){
                std::vector<Token> expr = {currentExpr->tokenList.at(m_index-1), currentExpr->tokenList.at(m_index + 1)};
                currentExpr->tokenList.erase(currentExpr->tokenList.begin()+ m_index -1, currentExpr->tokenList.begin()+m_index + 2);
                currentExpr->tokenList.insert( currentExpr->tokenList.begin()+m_index -1, Token({.type = TokenType::pow, .expr = new std::vector<Token>(expr)}));
                --m_index;
            }
        } while(m_index == 0 ? m_index= 0 : m_index--);
    }



    void parseFact() {

        std::cout << "Parsing factorials " << currentExpr->tokenList.size() << std::endl;
        std::cout.flush();
        m_index = currentExpr->tokenList.size()-1;
        std::cout << m_index << std::endl;
        do{
            if(peek().has_value() && peek().value().type == TokenType::fact){
                std::vector<Token> expr = {currentExpr->tokenList.at(m_index-1)};
                currentExpr->tokenList.erase(currentExpr->tokenList.begin()+ m_index -1, currentExpr->tokenList.begin()+m_index+1);
                currentExpr->tokenList.insert( currentExpr->tokenList.begin()+m_index -1, Token({.type = TokenType::fact, .expr = new std::vector<Token>(expr)}));
                --m_index;
            }
        } while(m_index == 0 ? m_index= 0 : m_index--);
    }

public:

    explicit Parser(std::vector<Token> tokens) : m_tokens(std::move(tokens)){
        if(!m_tokens.empty()){
            currentExpr = new expression(m_tokens);
            seperateExpr(); // seperates all the ';'
            size_t tempExprsSize = exprs.size(); // the following function will add some expressions and we only want to itterate on the original ones
            delete currentExpr;
            size_t startExpr = findRange();
            for(size_t i(startExpr); i < tempExprsSize; ++i){
                currentExpr = new expression(exprs.at(i));
                std::cout << currentExpr->tokenList.size() << " here\n";
                parseDeclaration(); // searches for 'Let [identifier] = [expr]'
                if(currentExpr == NULL) currentExpr = new expression(exprs.at(i));
                ParsePrint(); // searches for print [identifier]
            }
            for(size_t i(tempExprsSize); i < exprs.size(); ++i){
                std::cout << std::endl << std::endl << std::endl << "Parsing expression : " << i << std::endl << std::endl << std::endl;
                currentExpr = new expression(exprs[i]);
                parseFunctions();
                parsePar(currentExpr->tokenList);

                finalExpr.push_back(new FinalExpr(std::move(parse_expr(currentExpr->tokenList))));
                delete currentExpr;
            }
            currentExpr = nullptr;
        } else {
            std::cout << "Created an empty parser\n";
        }
    }

    ~Parser(){
        for(size_t i(0); i < finalExpr.size(); i++){
            delete finalExpr.at(i);
            finalExpr.at(i) = nullptr;
        }
        std::cout << "Finished parsing !" << std::endl;
    }

    std::unique_ptr<TokenNode> parse(expression const& parsedExpr){
        currentExpr = new expression(parsedExpr);
        parsePar(currentExpr->tokenList);
        parseFunctions();
        parseFact();
        parsePower();
        std::unique_ptr<TokenNode> root = parse_expr(currentExpr->tokenList);
        delete currentExpr;
        currentExpr = nullptr;
        return root;
    }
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
        std::cout << "Finished spereating expression\n";
    }

    [[nodiscard]] std::unique_ptr<TokenNode> parse_expr (std::span<Token> const tokens) const {
        std::cout << "Parsing expression\n";
        std::cout.flush();
        if (tokens.size() > 1){

            std::cout << "Searching for + and - ...\n" ;
            if(auto root1 = createNodeFromOp(tokens, {TokenType::add, TokenType::sub})){
                return std::move(*root1);
            }

            std::cout << "Searching for * and / ...\n" ;
            if(auto root2 = createNodeFromOp(tokens, {TokenType::mult, TokenType::div})){
                return std::move(*root2);
            }

            std::cerr << "Error : Something went wrong while parsing, two adjacent tokens aren't seperated by an operator\n";
            exit(EXIT_FAILURE);

        } else {std::cout << "Tokens is size 1, filling in the node\n";}
        return std::make_unique<TokenNode>(tokens[0]); //place Holder
    }


    void parsePar (std::vector<Token>& tokens){
        std::cout << "Parsing parenthesis\n";
        std::cout.flush();
        for (size_t i(0); i < tokens.size(); ++i) {
            if (tokens.at(i).type == TokenType::Lpar){
                unsigned short int parCounter = 1;
                size_t j  = i+1;
                std::vector<Token> subBuff = {};
                while(j < tokens.size()){
                    std::cout << "I was called\n";
                    if(tokens.at(j).type == TokenType::Lpar){parCounter +=1;}
                    else if(tokens.at(j).type == TokenType::Rpar){parCounter -=1;}
                    if(parCounter == 0){break;}
                    else{subBuff.push_back(tokens.at(j));}
                    ++j;
                }
                std::cout << "J = " << j << ", i = " << i << " and the size of tokens = " << tokens.size() << std::endl;
                std::cout << "Left token = " << static_cast<int>(tokens.at(i).type) << "\n Right one = " << static_cast<int>(tokens.at(j).type) << std::endl;
                tokens.erase(tokens.begin()+ i, tokens.begin()+j + 1);
                tokens.insert(tokens.begin()+i, Token({.type = TokenType::expr, .expr = new std::vector<Token>(subBuff)}));
                parsePar(subBuff);
            }
        }
    }

    void parseFunctions (){
        std::cout << "Parsing functions " << currentExpr->tokenList.size() << std::endl;
        std::cout.flush();
        m_index = currentExpr->tokenList.size()-1;
        std::cout << m_index << std::endl;
        do{
            if(peek().has_value() && isFunc(peek().value().type)){
                size_t startFunc = m_index;
                std::cout << "Start of function at : " << startFunc <<std::endl;
                TokenType type = consume().type; // consuming the function token
                expect(TokenType::Lspar);
                std::vector<Token> expr;
                unsigned short int parCounter = 1;
                while(peek().has_value() && parCounter > 0) {
                    if (peek().value().type == TokenType::Lspar) {
                        parCounter += 1;
                        consume();
                    } else if (peek().value().type == TokenType::Rspar) {parCounter -=1; consume();}
                    if (parCounter != 0) {
                        expr.push_back(consume());
                    }
                    std::cout << "still in the inner loop\n";
                }
                currentExpr->tokenList.erase(currentExpr->tokenList.begin()+startFunc, currentExpr->tokenList.begin()+m_index);
                currentExpr->tokenList.insert( currentExpr->tokenList.begin()+startFunc, Token({.type = type, .expr = new std::vector<Token>(expr)}));
                m_index = startFunc;
                std::cout << "Giving back value : " << m_index << std::endl;
            }
            std::cout << "Still in the loop : " << m_index << std::endl;
        } while(m_index == 0 ? m_index= 0 : m_index--);
    }

    void parseDeclaration(){
        m_index = 0;
        if (peek().has_value() && peek().value().type == TokenType::Let){
            consume(); //consume the 'Let'
            std::string name = expect(TokenType::variable).value_or(); //get identifier
            expect(TokenType::equal);
            std::vector<Token> val;
            while(peek().has_value()){
                val.push_back(consume());
            }
            delete currentExpr;
            outputString += declareVar(name, parse(expression(val)));
            varList.push_back(var(name, findDependencies(val)));

        } else {std::cout << "not a declaration, moving on\n";}
    }


    void ParsePrint (){
        m_index = 0;
        if(peek().has_value() && peek().value().type == TokenType::print){
            consume(); //consume the print
            std::vector<Token> buffer;
            while (peek().has_value()){
                buffer.push_back(consume());
            }
            delete currentExpr;
            outputString += printValue(parse(expression(buffer)));
        }
    }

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

    std::string writeInCfile() const {
        //applying on the currentExpression
        //get each node of the parse tree of the expression from left to right bottom to top
        return outputString;
    }

    std::string writeHead() const {
        return headStr;
    }

    std::vector<std::pair<std::string, std::array<double, 2>>> getRange() const {
        return varRanges;
    }

    bool isARangeVar(std::string const& ident)const{
        for(auto const& var : varRanges){
            if(ident == var.first) return true;
        }
        return false;
    }

    [[nodiscard]] std::string writeRangeVars () const{
        return rangeDeclarationStr;
    }
    inline std::vector<var> getVarList () const {
      return varList;
    }

    std::vector<std::string> findDependencies (std::vector<Token> const& tokenList) const{
      std::vector<std::string> depens = {};
      for (Token const& token : tokenList){
        if (token.type == TokenType::variable){
          depens.push_back(token.value_or()); 
        }
      }
    return depens;
  } 
};

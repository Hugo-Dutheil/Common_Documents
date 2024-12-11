#pragma once

#include "TokensToFunc.hpp"
#include "tokenization.hpp"
#include <cstdlib>
#include <iostream>
#include <memory>
#include <ostream>
#include <string>
#include <sstream>
#include <utility>
#include <variant>

class TokenNode;
class ExprNode;

enum class nodeType {node, tokenNode, exprNode, funcNode};

class Node {

protected:
    std::unique_ptr<Node> left;
    std::unique_ptr<Node> right;
    nodeType type;


public:
    explicit Node (std::unique_ptr<Node> _left = nullptr, std::unique_ptr<Node> _right = nullptr) {
        left = std::move(_left);
        right= std::move(_right);
        type = nodeType::node;
    }
    Node(Node&&) noexcept = default;
    ~Node () = default;

    inline void setLeft(std::unique_ptr<Node> _left){left = std::move(_left);}
    inline void setRight(std::unique_ptr<Node> _right){right = std::move(_right);}

    inline Node* Left() {return this->left.get();}
    inline Node* Right() const {return this->right.get();}
    inline nodeType getType() const {return type;}
 //   inline virtual std::variant<Token, expression> Data(){
 //       std::cerr << "Error : attempting to access node Data : regular node does not contain data\n";
 //       exit(EXIT_FAILURE);
 //   }
    inline virtual Token Data(){ std::cerr << "you fucked up\n"; exit(EXIT_FAILURE);}

    virtual std::string display() const{return "Kill yourself, now\n";}

    friend std::ostream& operator<<(std::ostream& output, Node const& obj);
};

std::ostream& operator<<(std::ostream& output, Node const& obj);

class TokenNode : public Node {
private:
    Token data;
public:
    explicit TokenNode (Token const& _data, std::unique_ptr<Node> _left = nullptr, std::unique_ptr<Node> _right = nullptr)
    : data(_data), Node(std::move(_left), std::move(_right)){
        type = nodeType::tokenNode;
    }

    [[nodiscard]] TokenNode(TokenNode&& _other) noexcept = default;

    // inline std::variant<Token, expression> Data() override {return data;}
    inline Token Data() override {return data;}
    inline void setData(Token const& _data){data = _data;}

    std::string display() const override {
        std::stringstream ss;
        ss << static_cast<int>(this->data.type);
        return ss.str();
    }
};
/*
class ExprNode : public Node {
private:
    expression data;
public:
    explicit ExprNode (expression const& _data, std::unique_ptr<Node> _left = nullptr, std::unique_ptr<Node> _right = nullptr)
    : data(_data), Node(std::move(_left), std::move(_right)){
        type = nodeType::exprNode;
    }
    inline std::variant<Token, expression> Data() override {return data;}
    inline void setData(expression const& _data){data = _data;}

    std::string display() const override {
        return "This contains an expression\n";
    }
};
*/
// class varNode : public Node {

// private:
//     var Var;
// public:
//     varNode(var const& _Var, std::unique_ptr<Node> _left = nullptr, std::unique_ptr<Node> _right = nullptr) :
//     Var(_Var), Node(std::move(_left), std::move(_right)){}
// };

class FuncNode :public Node {
private:
    TokenType identifier;
public:
    FuncNode(TokenType const& type, std::unique_ptr<Node> _left = nullptr, std::unique_ptr<Node> _right = nullptr)
    : identifier(type), Node(std::move(_left), std::move(_right)) {}
};

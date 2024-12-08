#pragma once

#include "TokensToFunc.hpp"
#include "tokenization.hpp"
#include <memory>
#include <ostream>
#include <string>
#include <sstream>
#include <utility>

class Node {

protected:
    std::unique_ptr<Node> left;
    std::unique_ptr<Node> right;

public:
    explicit Node (std::unique_ptr<Node> _left = nullptr, std::unique_ptr<Node> _right = nullptr) {
        left = std::move(_left);
        right= std::move(_right);
    }
    Node(Node&&) noexcept = default;
    ~Node () = default;

    inline void setLeft(std::unique_ptr<Node> _left){left = std::move(_left);}
    inline void setRight(std::unique_ptr<Node> _right){right = std::move(_right);}

    inline Node* Left() {return this->left.get();}
    inline Node* Right() const {return this->right.get();}
    virtual std::string display() const{return "Kill yourself, now\n";}

    friend std::ostream& operator<<(std::ostream& output, Node const& obj);
};

std::ostream& operator<<(std::ostream& output, Node const& obj);

class TokenNode : public Node {
private:
    Token data;
public:
    explicit TokenNode (Token const& _data, std::unique_ptr<Node> _left = nullptr, std::unique_ptr<Node> _right = nullptr)
    : data(_data), Node(std::move(_left), std::move(_right)){}

    [[nodiscard]] TokenNode(TokenNode&& _other) noexcept = default;

    inline Token Data(){return data;}
    inline void setData(Token const& _data){data = _data;}

    std::string display() const override {
        std::stringstream ss;
        ss << static_cast<int>(this->data.type);
        return ss.str();
    }
};

class ExprNode : public Node {
private:
    expression data;
public:
    explicit ExprNode (expression const& _data, std::unique_ptr<Node> _left = nullptr, std::unique_ptr<Node> _right = nullptr)
    : data(_data), Node(std::move(_left), std::move(_right)){}
    inline expression Data(){return data;}
    inline void setData(expression const& _data){data = _data;}

    std::string display() const override {
        return "This contains an expression\n";
    }
};

// class varNode : public Node {

// private:
//     var Var;
// public:
//     varNode(var const& _Var, std::unique_ptr<Node> _left = nullptr, std::unique_ptr<Node> _right = nullptr) :
//     Var(_Var), Node(std::move(_left), std::move(_right)){}
// };

class funcNode :public Node {
private:
    TokenType identifier;
public:
    funcNode(TokenType const& type, std::unique_ptr<Node> _left = nullptr, std::unique_ptr<Node> _right = nullptr)
    : identifier(type), Node(std::move(_left), std::move(_right)) {}
};

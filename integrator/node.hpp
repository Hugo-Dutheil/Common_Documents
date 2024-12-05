#pragma once

#include "TokensToFunc.hpp"
#include "tokenization.hpp"
#include <ostream>
#include <random>
#include <string>
#include <sstream>
class Node {

private:
    Node* left;
    Node* right;

public:
    explicit Node (Node* _left = nullptr, Node* _right = nullptr)
    : left(_left), right(_right) {}

    ~Node (){
        left = nullptr; delete left;
        right = nullptr; delete right;
    }

    inline void setLeft(Node _left){left = new Node(_left);}
    inline void setRight(Node _right){right = new Node(_right);}
    virtual inline Node* getSelf(){return this;};

    inline Node* Left() {return left->getSelf();}
    inline Node* Right() {return right->getSelf();}
    virtual std::string display() const{return "Kill yourself\n";}

    friend std::ostream& operator<<(std::ostream& output, Node const& obj);
};

std::ostream& operator<<(std::ostream& output, Node const& obj){
    output << obj.display();
    return output;
}

class TokenNode : public Node {
private:
    Token data;
public:
    explicit TokenNode (Token const& _data, Node* _left = nullptr, Node* _right = nullptr)
    : data(_data), Node(_left, _right){}
    inline Token Data(){return data;}
    inline void setData(Token const& _data){data = _data;}
    inline TokenNode* getSelf() override {return this;}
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
    explicit ExprNode (expression const& _data, Node* _left = nullptr, Node* _right = nullptr)
    : data(_data), Node(_left, _right){}
    inline expression Data(){return data;}
    inline void setData(expression const& _data){data = _data;}
    inline ExprNode* getSelf() override {return this;}
    std::string display() const override {
        return "This contains an expression\n";
    }
};

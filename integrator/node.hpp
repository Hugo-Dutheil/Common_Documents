#pragma once

#include "TokensToFunc.hpp"
#include "tokenization.hpp"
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

    inline Node* Left() {return left;}
    inline Node* Right() {return right;}
};

class TokenNode : public Node {
private:
    Token data;
public:
    explicit TokenNode (Token const& _data, Node* _left = nullptr, Node* _right = nullptr)
    : data(_data), Node(_left, _right){}
    inline Token Data(){return data;}
    inline void setData(Token const& _data){data = _data;}
};

class ExprNode : public Node {
private:
    expression data;
public:
    explicit ExprNode (expression const& _data, Node* _left = nullptr, Node* _right = nullptr)
    : data(_data), Node(_left, _right){}
    inline expression Data(){return data;}
    inline void setData(expression const& _data){data = _data;}
};

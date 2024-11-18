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

    inline Node* Left() {return left;}
    inline Node* Right() {return right;}
};

class TokenNode : Node {
private:
    Token data;
public:
    explicit TokenNode (Token const& _data, Node* _left = nullptr, Node* _right = nullptr)
    : data(_data), Node(_left, _right){}
    inline Token Data(){return data;}
};

class ExprNode : Node {
private:
    expression data;
public:
    explicit ExprNode (expression const& _data, Node* _left = nullptr, Node* _right = nullptr)
    : data(_data), Node(_left, _right){}
    inline expression Data(){return data;}
};

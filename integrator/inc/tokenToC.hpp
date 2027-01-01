#pragma once

#include <memory>
#include <string>
#include "node.hpp"
#include "tokenization.hpp"

std::string tokenToC(Token const& token);
std::string nodesToC(Node* root);
std::string declareVar(std::string const& identifier, std::unique_ptr<TokenNode> root);
std::string printValue(std::unique_ptr<TokenNode> const toPrint);
std::string writeGraphing(std::unique_ptr<TokenNode> const root);

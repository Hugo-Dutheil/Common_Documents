#pragma once

#include <fstream>
#include <memory>
#include <string>
#include "node.hpp"
#include "tokenization.hpp"
#include "TokensToFunc.hpp"

std::string tokenToC(Token const& token);
std::string nodesToC(Node* root);
std::string declareVar(std::string const& identifier, std::unique_ptr<TokenNode> root);

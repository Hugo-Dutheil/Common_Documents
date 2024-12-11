#pragma once

#include <fstream>
#include <memory>
#include <string>
#include "node.hpp"
#include "tokenization.hpp"
#include "TokensToFunc.hpp"

std::string tokenToC(Token const& token);
std::string nodesToC(Node* root);
void declareVar(std::ofstream& inputFile, std::string const& identifier, std::unique_ptr<TokenNode> root);

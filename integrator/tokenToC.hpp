#pragma once

#include <fstream>
#include <memory>
#include <string>
#include "node.hpp"
#include "tokenization.hpp"
#include "TokensToFunc.hpp"

std::string tokenToC(Token token, std::optional<var> variable);
std::string nodesToC(TokenNode* root);
void declareVar(std::ofstream& inputFile, std::string const& identifier, std::unique_ptr<TokenNode> root);

#pragma once

#include <string>
#include "tokenization.hpp"
#include "TokensToFunc.hpp"

std::string tokenToC(Token token, var variable = {});

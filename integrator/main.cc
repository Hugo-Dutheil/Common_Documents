#include <cstdlib>
#include <string>
#include <iostream>
#include <sstream>
#include <vector>
#include "parser.hpp"
#include "tokenization.hpp"
#include "constants.hpp"



int main(int argc, char* argv[]){

    std::string contents;
    std::ifstream input(argv[1], std::ios::in);
    std::stringstream contents_stream;
    contents_stream << input.rdbuf();
    contents = contents_stream.str();
    std::cout << contents << std::endl;
    Tokenizer lexer(contents);
    std::vector<Token> tokens = lexer.tokenize();
    Parser parser (tokens, std::string(OUTPUT_FILE) + std::string(CFILE_SUFFIX));
    return EXIT_SUCCESS;
}

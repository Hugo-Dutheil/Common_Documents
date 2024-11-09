#include<string>
#include<iostream>
#include<sstream>
#include"tokenization.hpp"


int main(int argc, char* argv[]){

    std::string contents;
    std::ifstream input(argv[1], std::ios::in);
    std::stringstream contents_stream;
    contents_stream << input.rdbuf();
    contents = contents_stream.str();
    std::cout << contents << std::endl;
    Tokenizer lexer(contents);
    lexer.tokenize();
    return EXIT_SUCCESS;
}

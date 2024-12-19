#include <cstdlib>
#include <fstream>
#include <string>
#include <iostream>
#include <sstream>
#include <vector>
#include "parser.hpp"
#include "tokenization.hpp"
#include "constants.hpp"

int main(int argc, char* argv[]){
    std::string CFILE =  std::string(OUTPUT_FILE) + std::string(CFILE_SUFFIX);
    std::string contents;
    std::ifstream input(argv[1], std::ios::in);
    std::stringstream contents_stream;
    contents_stream << input.rdbuf();
    contents = contents_stream.str();
    std::cout << contents << std::endl;
    Tokenizer lexer(contents);
    std::vector<Token> tokens = lexer.tokenize();

    std::ofstream outputfileC;
    outputfileC = std::ofstream(CFILE);
    outputfileC.precision(15);
    outputfileC << "#include \"customMath.hpp\"\n#include<cmath>\n#include<iostream>\n\n"<<
    "int main () {\n";

    Parser parser (tokens);
    parser.writeInCfile(outputfileC);

    outputfileC << "\nreturn 0;\n}";

    return EXIT_SUCCESS;
}

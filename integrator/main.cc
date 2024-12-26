#include <array>
#include <cstddef>
#include <cstdlib>
#include <fstream>
#include <string>
#include <iostream>
#include <sstream>
#include <vector>
#include "parser.hpp"
#include "tokenization.hpp"
#include "constants.hpp"


std::string createAloop (std::string const& iterator, size_t iterations, std::string const& toInsert){

    std::string str = "\nfor (short unsigned int " + iterator + "(0); " + iterator
                    + "<" + std::to_string(Npoints) + "; ++" + iterator + "){\n ";
    --iterations;
    if(iterations > 0){
        str += createAloop(iterator + std::to_string(iterations), iterations, toInsert);
    } else {
        str += toInsert;
    }

    str += "\n}";
    return str;
}

std::string evaluationString (std::string const& iterator, size_t iterations, std::string const& toInsert){

}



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
    outputfileC << "#include \"customMath.hpp\"\n#include<cmath>\n#include<iostream>\n#include<fstream>\n#include<array>\n\n"<<
    "int main () {\n";

    Parser parser (tokens);
    parser.writeInCfile(outputfileC);
    std::vector<std::pair<std::string, std::array<double, 2>>> varRanges = parser.getRange();    outputfileC << "std::ofstream ofs("<< RESULT_FILE << ");\nofs.precision(15);\n\n";

    for (size_t i (0); i < varRanges.size(); ++i) {
        outputfileC << "\nstd::cout << \"There are :\" << " << varRanges.size() << "<< \" variables declared\" << std::endl;\n" ;
    }

    std::string toInsert = "";

    outputfileC << createAloop("iterator", varRanges.size(), toInsert);


    outputfileC << "\nreturn 0;\n}";

    return EXIT_SUCCESS;
}

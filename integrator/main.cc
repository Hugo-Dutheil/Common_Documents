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


std::string createAloop (std::vector<std::pair<std::string, std::array<double, 2>>> const& varRange, std::string const& toInsert, size_t counter = 0){

    std::string str = "\nfor (auto const& " + varRange.at(counter).first + " : " + varRange.at(counter).first +"){\n ";
    ++counter;
    if(!(counter >= varRange.size())){
        str += createAloop(varRange, toInsert, counter);
    } else {
        str += toInsert;
    }
    str += "\n}";
    return str;
}

std::string evaluationString (std::string const& iterator, size_t iterations, std::string const& toInsert){

}



int main(int argc, char* argv[]){
    std::string CFILE =  std::string(OUTPUT_FILE) + std::string(CFILE_EXTENSION);
    std::string contents;
    std::ifstream input(argv[1], std::ios::in);
    std::stringstream contents_stream;
    contents_stream << input.rdbuf();
    contents = contents_stream.str();
    std::cout << contents << std::endl;
    Tokenizer lexer(contents);
    std::vector<Token> tokens = lexer.tokenize();
    std::vector<std::string> variables = lexer.getVarList();

    std::string initialization;
    std::string head;
    std::string loops;
    std::string tail;

    std::ofstream INFO_FILE;
    INFO_FILE = std::ofstream("INFO_FILE.info");
    INFO_FILE << "% INFORMATION FILE\n";

    std::ofstream outputfileC;
    outputfileC = std::ofstream(CFILE);
    outputfileC.precision(15);
    initialization += "#include \"customMath.hpp\"\n#include<cmath>\n#include<iostream>\n#include<fstream>\n#include<array>\n\nint main () {\n";

    Parser parser (tokens);
    std::vector<std::pair<std::string, std::array<double, 2>>> varRanges = parser.getRange();
    for (int i (0); i < variables.size(); ++i){
        head += "std::ofstream ofs_" + variables.at(i)+"(\"" + variables.at(i) + "_" + std::string(RESULT_FILE) + "\"" + ");\nofs_" +variables.at(i) + ".precision(15);\n\n";
    }

    head += parser.writeRangeVars();

    head += parser.writeHead();

    std::string toInsert = parser.writeInCfile();
    if(!varRanges.empty()){
        loops += createAloop(varRanges, toInsert);
    } else {
        loops += toInsert;
    }
    tail += "\nreturn 0;\n}";

    outputfileC << initialization << head << loops << tail;
    for (auto const& var : varRanges){
      INFO_FILE << var.first << ", " << var.second[0] << ", " << var.second[1] << std::endl;
    }
    return EXIT_SUCCESS;
}

/*
* HANDLES FINDING AND INITIALIZING THE OUTPUT FILE
* CREATES THE TOKENIZER AND LEXER AND CALLS THEM 
* ON THE INPUT FILE
*/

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

void writeInfoFile(std::ofstream& INFO_FILE,
                   std::vector<std::pair<std::string, std::array<double, 2>>> const& paramRanges,
                   std::vector<var> const& varList){
    for (auto const& var : paramRanges){
      INFO_FILE << var.first << "," << var.second[0] << "," << var.second[1] << std::endl;
    }
    INFO_FILE << "% VARIABLES\n";
    for (auto const& var : varList) {
      INFO_FILE << var.getName();
      for (auto const& dep : var.getDependencies()){
        INFO_FILE << ',' << dep;
      }
        INFO_FILE << '\n';
    }
}

std::string createAloop (std::string const& toInsert, std::vector<std::string> const& depends, size_t counter = 0){
    /* Creates a loop with the following syntax
    *  for (auto const& _<dependence #1> : <dependence #1>){ 
    *     for (auto const& _<dependence #2> : <dependence #2>){ 
    *       ...
    *             ){
    *                 <toInsert>
    *             }
    *       ...
    *     }
    *  }
    *  By recursively calling itself with an iterator to keep track of the depth
    */
    std::string str = "\nfor (auto const& _" + depends.at(counter) + " : " + depends.at(counter) +"){\n ";
    ++counter;
    if(!(counter >= depends.size())){
        str += createAloop( toInsert, depends, counter);
    } else {
        str += toInsert;
    }
    str += "\n}";
    return str;
}

std::string evaluationString (std::string const& iterator, size_t iterations, std::string const& toInsert){
 // TODO: what is this suppose to do?
}

void addToCounter (std::string const& dep, std::vector<std::pair<std::string, std::vector<std::string>>>& possibleIdent) {
  /*
  * TODO: come back and check exactly what it maps
  */
  for (auto& ident : possibleIdent){
    if(dep == ident.first){
      ident.second.push_back(dep);
    }
  }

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
//     std::vector<std::string> params = lexer.getParamList();

//     for (auto const& param : params){
//     std::cout << "NEXT PARAMETER : " << param << std::endl;
//   }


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
    initialization += "#include \"customMath.hpp\"\n#include<cmath>\n";
    initialization += "#include<iostream>\n#include<fstream>\n#include<array>\n#include\"customVector.hpp\"\n\nint main () {\n";

    Parser parser (tokens);
    std::vector<std::pair<std::string, std::array<double, 2>>> paramRanges = parser.getRange();
    std::vector<var> varList = parser.getVarList();
    for (int i (0); i < varList.size(); ++i){
        head += "std::ofstream ofs_" + varList.at(i).getName()+"(\"" +
                varList.at(i).getName() + 
                std::string(RESULT_FILE) + "\"" + ");\nofs_" +
                varList.at(i).getName() + 
                ".precision(15);\n\n";
    }
    // Construct the loop structure 

//     std::vector<std::pair<std::string, std::vector<std::string>>> paramCounter; 
// 
//     for (auto const& var : varList){
//       for (auto const& dep : var.getDependencies()){
//         addToCounter(dep, paramCounter);  
//       }  
//     }
//     unsigned int currentMax = 0;
//     std::string mostUsedParam =  "NONE";
//     for (auto const& _param : paramCounter){
//       if (_param.second.size() > currentMax){
//         currentMax = _param.second.size();
//         mostUsedParam = _param.first;
//       }
//     }
    // constructs the beginning of the output file
    head += parser.writeRangeVars();
    head += parser.writeHead();

    // constructs the string to insert in the variable loops
    std::string toInsert = parser.writeInCfile();
    for(auto const& var : varList){
      if(!var.getDependencies().empty()){
        loops+= createAloop(toInsert, var.getDependencies());
//       }
//     if(!paramRanges.empty()){
//         loops += createAloop(paramRanges, toInsertm);
      } else {
        loops += toInsert;
      }
    }

    // constructs the end of the output file 
    tail += "\nreturn 0;\n}";

    writeInfoFile(INFO_FILE, paramRanges, varList); // Writing all the variables used in the info file

    outputfileC << initialization << head << loops << tail; // writes the .cc output file 
    return EXIT_SUCCESS;
}

#include <clocale>
#include <cstddef>
#include <cstdlib>
#include <cwctype>
#include <fstream>
#include <iostream>
#include <optional>
#include <sstream>
#include <type_traits>
#include <vector>
#include <string>
#include <cctype>
#include <sstream>
#include "tokenization.hpp"
using namespace std;

/*
linear : => \alpha_i y^{(i)}
Vector of components, 1 for negative powers, 1 for postive ones
pow = 0 <=> x
pow = 1 <=> y
*/
// class func;

// using Polynome = pair<vector<vector<func>>, array<size_t,2>>;

// class func {
// private:
//     Polynome poly;
//     Polynome Exp;
//     Polynome Log;
//     Polynome sin;
//     Polynome cos;
//     Polynome sinh;
//     Polynome cosh;

// public:
//     func(Polynome const& polynome, Polynome const& exponential, Polynome const& Logarithm, Polynome const& sinus, Polynome const& cosinus, Polynome const& sinush, Polynome const& cosinush)
//     : poly(polynome), Exp(exponential), Log(Logarithm), sin(sinus), cos(cosinus), sinh(sinush), cosh(cosinush)
//     {}
//     ~func() = default;
// };
// //MAY WANT TO REPLACE THIS WITH A NODETREE

// // Must integrate  n times, n = vector.size()
// void integrate(vector<double> PositivePow, vector<double> NegativePow){
//    for (size_t i = 0; i < PositivePow.size(); i++) {

//    }
// }

// // Solution is a vector of parameters of a taylor series
// // => Frobinius
// // Insert a_i x^i in ODE, Take values of lowest power, set it = 0
// // Need an array that can take in functions => create function class


// int main(){
//     return 0;
// }
//
// input style : x²*log(3*x) + 16.3*exp(5*x) (implied = 0), which would be a string => I need to parse the string
// and seperatre the expression into tokens of functions. => create parser and tokens





std::string token_to_value(const std::vector<Token>& tokens){
    std::string output;
    for(size_t i = 0; i < tokens.size(); i++){
        const Token& currentToken = tokens.at(i);
        if (currentToken.type == TokenType::exp){
            if(i + 1 < tokens.size() && tokens.at(i+1).type == TokenType::Lpar){

            }
            else{
                std::cerr << "Error : Expected '(' after 'exp'"<< endl;
                exit(EXIT_FAILURE);
            }
        }
    }
    return output;
}


int main(int argc, char* argv[]){

    std::string contents;
    std::ifstream input(argv[1], std::ios::in);
    {    std::stringstream contents_stream;
        contents_stream << input.rdbuf();
        contents = contents_stream.str();
    }
    std::cout << contents << endl;
    tokenize(contents);

    return EXIT_SUCCESS;
}

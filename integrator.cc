#include <cstddef>
#include <iostream>
#include <optional>
#include <utility>
#include <vector>
#include <string>
#include <cctype>
#include <locale>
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

//tokens
class Tokenizer {
public:
    void initiate(){}
    void endToken(){}

    char peek(){
        return (equation.at(pos));
    }

    void consume(){
        if (pos < equation.size()) {pos++;}
    }

    string processToken(){
        string nextToken("");
        while(isspace(peek(), loc)) {consume();}
        if (isalpha(peek(), loc)){
            while(isalpha(peek(), loc)){
                nextToken += peek();
                consume();
            }
        return nextToken;
        }
        if (isdigit(peek(), loc)){
            while (isdigit(peek(), loc)) {
                nextToken += peek();
                consume();
            }
        return nextToken;
        }
    std::cerr << "could not process token, neither ws, word, or number" << endl;
    return "";
    }

private:
    string equation;
    size_t pos;
    locale loc;

};

enum class token {};

class parser {

private:
    Tokenizer& tokenizer;
    string currentToken;

    void parseStatement(){
        if (currentToken == "exp"){
            parseAssignment();
        } else {
            pareAssignment();
        }
    }

    void parseAssignment(){
        std::string varName = tokenizer.processToken();
        currentToken = tokenizer.processToken();
        std::string value = parseExpression();
        std::cout << "Parsed assignment: " << varName << " = " << value << endl;
    }

public:
    void parse(){
        currentToken = tokenizer.processToken();
        while(!currentToken.empty()){
            parseStatement();
            currentToken = tokenizer.processToken();
        }
    }

};


enum func{polynome};
class SummableFunc;
using Series = vector<pair<SummableFunc,int>>;
Series transferFuncTaylor(func const& function){
    switch (function) {

    }
}

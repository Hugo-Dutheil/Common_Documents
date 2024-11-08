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



int main(){
    std::cout << "hey \n";
    return 0;
}

#include "customMath.hpp"
#include<cmath>
#include<iostream>

int main () {
double x = 2;
double y = CM::exp(x)*(12/4)+1;
std::cout << y << "\n";

return 0;
}
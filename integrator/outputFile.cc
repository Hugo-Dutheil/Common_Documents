#include "customMath.hpp"
#include<cmath>
#include <iostream>
#include <ostream>

int main () {
double x = 1;
double y = CM::exp(x)*(12/4)+1;
std::cout << y << std::endl;

return 0;
}

#include "customMath.hpp"
#include<cmath>
#include<iostream>
#include<fstream>
#include<array>
#include"customVector.hpp"

int main () {
std::ofstream ofs_x("x_results.OUT");
ofs_x.precision(15);

std::ofstream ofs_w("w_results.OUT");
ofs_w.precision(15);

std::ofstream ofs_exponentiel("exponentiel_results.OUT");
ofs_exponentiel.precision(15);

std::array<double, 50> z {0.000000, 0.204082, 0.408163, 0.612245, 0.816327, 1.020408, 1.224490, 1.428571, 1.632653, 1.836735, 2.040816, 2.244898, 2.448980, 2.653061, 2.857143, 3.061224, 3.265306, 3.469388, 3.673469, 3.877551, 4.081633, 4.285714, 4.489796, 4.693878, 4.897959, 5.102041, 5.306122, 5.510204, 5.714286, 5.918367, 6.122449, 6.326531, 6.530612, 6.734694, 6.938776, 7.142857, 7.346939, 7.551020, 7.755102, 7.959184, 8.163265, 8.367347, 8.571429, 8.775510, 8.979592, 9.183673, 9.387755, 9.591837, 9.795918, 10.000000};
std::array<double, 50> test {12.000000, 12.775510, 13.551020, 14.326531, 15.102041, 15.877551, 16.653061, 17.428571, 18.204082, 18.979592, 19.755102, 20.530612, 21.306122, 22.081633, 22.857143, 23.632653, 24.408163, 25.183673, 25.959184, 26.734694, 27.510204, 28.285714, 29.061224, 29.836735, 30.612245, 31.387755, 32.163265, 32.938776, 33.714286, 34.489796, 35.265306, 36.040816, 36.816327, 37.591837, 38.367347, 39.142857, 39.918367, 40.693878, 41.469388, 42.244898, 43.020408, 43.795918, 44.571429, 45.346939, 46.122449, 46.897959, 47.673469, 48.448980, 49.224490, 50.000000};
customVector x = customVector({1});
customVector w = customVector({5})*z+x;
customVector exponentiel = customVectorCM::exp(x)*(CM::fact(({4}))/({4.5}))+1.^2;
std::cout << exponentiel << "\n";

for (auto const& _z : z){
 
for (auto const& _x : x){
 customVector x = customVector({1});
customVector w = customVector({5})*z+x;
customVector exponentiel = customVectorCM::exp(x)*(CM::fact(({4}))/({4.5}))+1.^2;
std::cout << exponentiel << "\n";

}
}
for (auto const& _x : x){
 customVector x = customVector({1});
customVector w = customVector({5})*z+x;
customVector exponentiel = customVectorCM::exp(x)*(CM::fact(({4}))/({4.5}))+1.^2;
std::cout << exponentiel << "\n";

}
return 0;
}
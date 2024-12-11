#include <cstdlib>
#include <fstream>
#include "node.hpp"
std::ostream& operator<<(std::ostream& output, Node const& obj){
    output << obj.display();
    return output;
}

#include "tokenization.hpp"
#include <iostream>
#include <fstream>



class var {

private:
    std::optional<double> beginRange;
    std::optional<double> endRange;
    std::optional<double> value;

    void checkRange () {
        if(!value.has_value()){
            if(!beginRange.has_value()){
                std::cerr << "Error : Expecting either a value or a range\n";
                exit(EXIT_FAILURE);
            }
            if(!endRange.has_value()){
                std::cerr  << "Error : No end of range\n";
                exit(EXIT_FAILURE);
            }
        }
    }

};

struct hyperGeo {
    int a;
    int b;
    int c;
    int d;
    std::string var;
};

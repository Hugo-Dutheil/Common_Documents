#include "tokenization.hpp"
#include <cstdlib>
#include <iostream>
#include <fstream>
#include <string>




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
    std::string a;
    std::string b;
    std::string c;
    std::string var;

    void checkValues() {
        if (a.find('.') != std::string::npos ||
            b.find('.') != std::string::npos ||
            c.find('.') != std::string::npos)
        {
            std::cerr << "Error : a, b, or c was float. Expected int\n";
            exit(EXIT_FAILURE);
        }
    }

    std::string printFunc(){
        checkValues();
        return "sum(fact(" + a + ")*fact(" + b + ")*" + var + "/(fact(" + c + ")), 0, EHN)";
    }
};

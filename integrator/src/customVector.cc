#include<vector>
#include"customVector.hpp"
#include<variant>
#include"constants.hpp"
#include<iostream>
#include<cmath>

void checkZeros(customVector const& toCheck){
  for(auto const& element : toCheck.getData()){
      if(element < epsilon && element > -epsilon ){
        std::cerr << "Error : Attempted to divide by 0. abort.\n";
        exit(EXIT_FAILURE);
      }
    }
}
void checkZeros(double const& toCheck ){
  if(toCheck < epsilon && toCheck > -epsilon ){
    std::cerr << "Error : Attempted to divide by 0. abort.\n";
    exit(EXIT_FAILURE);
  }
}



std::vector<double> customVector::getData() const{
  return this->vect;
}

customVector customVector::operator*(double const& factor){
  customVector ret = customVector(this->vect);
  for (int i(0); i < this->vect.size(); ++i){
    ret.vect.at(i) = this->vect.at(i) * factor;
  }
 return ret; 
}

customVector customVector::operator*(customVector const& factor){
  customVector ret = customVector(this->vect);
  for (int i(0); i < this->vect.size(); ++i){
    ret.vect.at(i) = this->vect.at(i) * factor.vect.at(i);
  }
 return ret; 
}

customVector customVector::operator/(double const& factor){
  checkZeros(factor);
  customVector ret = customVector(this->vect);
  for (int i(0); i < this->vect.size(); ++i){
    ret.vect.at(i) = this->vect.at(i) / factor;
  }
 return ret; 
}

customVector customVector::operator/(customVector const& factor){
  checkZeros(factor);
  customVector ret = customVector(this->vect);
  for (int i(0); i < this->vect.size(); ++i){
    ret.vect.at(i) = this->vect.at(i) / factor.vect.at(i);
  }
 return ret; 
}
customVector::customVector(std::vector<double> const& values) : vect(values) {}

customVector customVector::operator+(double const& term){
  customVector ret = *this;
  for (int i(0); i < this->vect.size(); ++i){
    ret.vect.at(i) = this->vect.at(i) + term;
  }
 return ret; 
}

customVector customVector::operator+(customVector const& term){
  customVector ret = *this;
  for (int i(0); i < this->vect.size(); ++i){
    ret.vect.at(i) = this->vect.at(i) + term.vect.at(i);
  }
 return ret; 
}
customVector customVector::operator-(double const& term){
  customVector ret = *this;
  for (int i(0); i < this->vect.size(); ++i){
    ret.vect.at(i) = this->vect.at(i) - term;
  }
 return ret; 
}
customVector customVector::operator-(customVector const& term){
  customVector ret = *this;
  for (int i(0); i < this->vect.size(); ++i){
    ret.vect.at(i) = this->vect.at(i) - term.vect.at(i);
  }
 return ret; 
}

customVector customVector::operator^(double const& power){
  customVector ret = *this;
  for(int i(0); i < this->vect.size(); ++i){
    ret.vect.at(i) = pow(this->vect.at(i), power);
  }
  return ret;
}
customVector customVector::operator^(customVector const& power){
  if(power.vect.size() != 1){
    std::cerr << "Error : expecting power to be of non-tuple type.\n";
    exit(EXIT_FAILURE);
  }
  customVector ret = *this;
  for(int i(0); i < this->vect.size(); ++i){
    ret.vect.at(i) = pow(this->vect.at(i), power.vect.at(0));
  }
  return ret;
}

std::string customVector::operator<<(std::ofstream const& ofs) const {
  std::string str = "{";
  for (size_t i(0); i < this->vect.size() - 1; ++i){
    str += std::to_string(this->vect.at(i));
    str += ",";
  } 
  str += std::to_string(this->vect.at(this->vect.size()-1));
  str += "}";
  return str;
}

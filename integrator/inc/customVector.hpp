#pragma once

#include<vector>
#include<string>


class customVector {

private:
  std::vector<double> vect;

public:
  customVector(std::vector<double> const& values);
  customVector operator*(double const& factor);
  customVector operator*(customVector const& factor);
  customVector operator/(double const& factor);
  customVector operator/(customVector const& factor);
  customVector operator+(double const& term);
  customVector operator+(customVector const& term);
  customVector operator-(double const& term);
  customVector operator-(customVector const& term);
  customVector operator^(double const& power); 
  customVector operator^(customVector const& power); 
  std::vector<double> getData() const;
  std::string operator<<(std::ofstream const& ofs) const;
};

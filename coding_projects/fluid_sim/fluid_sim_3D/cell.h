#ifndef CELL_H
#define CELL_H

#include "vector3d.h"
#include "constants.h"

class Cell
{
public:
    Cell();

    double divergence() const;
    void setDivergenceToZero();
    Vector3D getVelocity(double const& relX, double const& relY, double const& relZ) const;
    void addFlow(enum_flow const& which, double const& value, bool const& setDivergence = true);
    double getFlow(enum_flow const& which) const;
    bool getIsWall() const {return isWall;}

    // Neighboring cells
    Cell* leftNeighbor;
    Cell* rightNeighbor;
    Cell* topNeighbor;
    Cell* bottomNeighbor;
    Cell* backNeighbor;
    Cell* frontNeighbor;

    // 8 corners of the cube
    Vector3D* top_back_left;
    Vector3D* top_back_right;
    Vector3D* top_front_left;
    Vector3D* top_front_right;
    Vector3D* bottom_back_left;
    Vector3D* bottom_back_right;
    Vector3D* bottom_front_left;
    Vector3D* bottom_front_right;

    Vector3D* left_front_bottom;
    Vector3D* right_front_bottom;
    Vector3D* left_back_bottom;
    Vector3D* right_back_bottom;
    Vector3D* left_front_top;
    Vector3D* right_front_top;
    Vector3D* left_back_top;
    Vector3D* right_back_top;

    // Must be in concordance with neighbor's values
    double* leftFlow;
    double* rightFlow;
    double* topFlow;
    double* bottomFlow;
    double* backFlow;
    double* frontFlow;

    bool isWall;
};

#endif // CELL_H

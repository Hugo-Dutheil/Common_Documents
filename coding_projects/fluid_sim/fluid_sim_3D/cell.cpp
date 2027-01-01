#include "cell.h"
#include "vector3d.h"
#include "constants.h"

Cell::Cell() {}

double Cell::divergence() const {
    return *this->leftFlow + *this->rightFlow + *this->topFlow + *this->bottomFlow + *this->backFlow + *this->frontFlow;
}

// Considers the position relative to the cube it is in i.e. percentage of the depth/height/width of the cube
// TODO: change to consider only the coordinates without creating Vecotr3D objects each time
Vector3D Cell::getVelocity(double const& relX, double const& relY, double const& relZ) const {
    Vector3D left_front = *this->left_front_bottom * relX + *this->left_front_top * (1.-relX);
    Vector3D right_front = *this->right_front_bottom * relX + *this->right_front_top * (1.-relX);

    Vector3D left_back = *this->left_back_bottom * relX + *this->left_back_top * (1.-relX);
    Vector3D right_back = *this->right_back_bottom * relX + *this->right_back_top * (1.-relY);

    Vector3D front = left_front * relY + right_front * (1.-relY);
    Vector3D back = left_back * relY + right_back * (1.-relY);

    Vector3D vel = front * relZ + back * (1.-relZ);

    return vel;
}

void Cell::setDivergenceToZero(){
    double divergence = this->divergence();
    const double reductionFactor = -1.*divergence/nFaces;
    this->addFlow(enum_flow::left, reductionFactor, false);
    this->addFlow(enum_flow::right, reductionFactor, false);
    this->addFlow(enum_flow::top, reductionFactor, false);
    this->addFlow(enum_flow::bottom, reductionFactor, false);
    this->addFlow(enum_flow::front, reductionFactor, false);
    this->addFlow(enum_flow::back, reductionFactor, false);
    return;
}

void Cell::addFlow(enum_flow const& which, double const& value, bool const& setDivergence){
    if (isWall) return;
    switch(which){
        case enum_flow::left: {
            if(this->leftNeighbor == nullptr || this->leftNeighbor->isWall){
                *leftFlow = 0;
                return;
            }
            *leftFlow += value;

            *top_back_left += unitX * (-value);
            *top_front_left += unitX * (-value);
            *bottom_back_left += unitX * (-value);
            *bottom_front_left += unitX * (-value);

            break;
        }
        case enum_flow::right: {
            if(this->rightNeighbor == nullptr || this->rightNeighbor->isWall){
                *rightFlow = 0;
                return;
            }
            *rightFlow += value;

            *top_back_right += unitX * value;
            *top_front_right += unitX * value;
            *bottom_back_right += unitX * value;
            *bottom_front_right += unitX * value;

            break;
        }
        case enum_flow::top: {
            if(this->topNeighbor == nullptr || this->topNeighbor->isWall){
                *topFlow = 0;
                return;
            }
            *topFlow += value;

            *top_back_left += unitY * value;
            *top_back_right += unitY * value;
            *top_front_left += unitY * value;
            *top_front_right += unitY * value;

            break;
        }
        case enum_flow::bottom: {
            if(this->bottomNeighbor == nullptr || this->bottomNeighbor->isWall){
                *bottomFlow = 0;
                return;
            }
            *bottomFlow += value;

            *bottom_back_left += unitY * (-value);
            *bottom_back_right += unitY * (-value);
            *bottom_front_left += unitY * (-value);
            *bottom_front_right += unitY * (-value);

            break;
        }
        case enum_flow::front: {
            if(this->frontNeighbor == nullptr || this->frontNeighbor->isWall){
                *frontFlow = 0;
                return;
            }
            *frontFlow += value;

            *top_front_left += unitZ * (-value);
            *top_front_right += unitZ * (-value);
            *bottom_front_left += unitZ * (-value);
            *bottom_front_right += unitZ * (-value);

            break;
        }
        case enum_flow::back: {
            if(this->backNeighbor == nullptr || this->backNeighbor->isWall){
                *backFlow = 0;
                return;
            }
            *backFlow += value;

            *top_back_left += unitZ * value;
            *top_back_right += unitZ * value;
            *bottom_back_left += unitZ * value;
            *bottom_back_right += unitZ * value;

            break;
        }

        default : {
            break;
        }
    }
    if (setDivergence) setDivergenceToZero();
    return;
}

double Cell::getFlow(enum_flow const& which) const{
    switch(which){
        case enum_flow::top: return *this->topFlow;
        case enum_flow::bottom: return *this->bottomFlow;
        case enum_flow::left: return *this->leftFlow;
        case enum_flow::right: return *this->rightFlow;
        case enum_flow::front: return *this->frontFlow;
        case enum_flow::back: return *this->backFlow;
    }
    return 0.;
}
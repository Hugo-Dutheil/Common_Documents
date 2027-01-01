#include "grid.h"
#include "cell.h"
#include <vector>

#define MAX_GRID_SIZE 100

Grid::Grid(QObject* parent)
    : QObject(parent),
    cells(width*height*depth),
    corners((width+1)*(height+1)*(depth+1))
{
    for (size_t w = 0; w < width; ++w){
        for (size_t d = 0; d < depth; ++d){
            cells[getIndex(w,d,0)].isWall = true;
            cells[getIndex(w,d,height-1)].isWall = true;
        }
    }

    for (size_t w = 0; w < width; ++w){
        for (size_t h = 0; h < height; ++h){
            cells[getIndex(w,0,h)].isWall = true;
            cells[getIndex(w,depth-1,h)].isWall = true;
        }
    }

    for (size_t d = 0; d < depth; ++d){
        for (size_t h = 0; h < height; ++h){
            cells[getIndex(0,d,h)].isWall = true;
            cells[getIndex(width-1,d,h)].isWall = true;
        }
    }


    for (size_t w = 1; w < width-1; ++w){
        for (size_t d = 1; d < depth-1; ++d){
            for (size_t h = 1; h < height-1; ++h){
                Cell* current = &cells[getIndex(w,d,h)];
                current->leftNeighbor   = &cells[getIndex(w-1,d,h)];
                current->rightNeighbor  = &cells[getIndex(w+1,d,h)];
                current->backNeighbor   = &cells[getIndex(w,d-1,h)];
                current->frontNeighbor  = &cells[getIndex(w,d+1,h)];
                current->bottomNeighbor = &cells[getIndex(w,d,h-1)];
                current->topNeighbor    = &cells[getIndex(w,d,h+1)];
            }
        }
    }

    for (size_t w = 1; w < width-1; ++w){
        for (size_t d = 1; d < depth-1; ++d){
            for (size_t h = 1; h < height-1; ++h){
                Cell* current = &cells[getIndex(w,d,h)];
                current->leftFlow   = current->leftNeighbor->rightFlow == nullptr ? new double(0.) : current->leftNeighbor->rightFlow;
                current->rightFlow  = current->rightNeighbor->leftFlow == nullptr ? new double(0.) : current->rightNeighbor->leftFlow;
                current->frontFlow  = current->frontNeighbor->backFlow == nullptr ? new double(0.) : current->frontNeighbor->backFlow;
                current->backFlow   = current->backNeighbor->frontFlow == nullptr ? new double(0.) : current->backNeighbor->frontFlow;
                current->topFlow    = current->topNeighbor->bottomFlow == nullptr ? new double(0.) : current->topNeighbor->bottomFlow;
                current->bottomFlow = current->bottomNeighbor->topFlow == nullptr ? new double(0.) : current->bottomNeighbor->topFlow;
            }
        }
    }

    for (size_t w = 0; w < width; ++w) {
        for (size_t d = 0; d < depth; ++d) {
            for (size_t h = 0; h < height; ++h) {
                Cell* current = &cells[getIndex(w, d, h)];

                current->bottom_back_left   = &corners[getCornerIndex(w,   d,   h)];
                current->bottom_back_right  = &corners[getCornerIndex(w+1, d,   h)];
                current->bottom_front_left  = &corners[getCornerIndex(w,   d+1, h)];
                current->bottom_front_right = &corners[getCornerIndex(w+1, d+1, h)];
                current->top_back_left      = &corners[getCornerIndex(w,   d,   h+1)];
                current->top_back_right     = &corners[getCornerIndex(w+1, d,   h+1)];
                current->top_front_left     = &corners[getCornerIndex(w,   d+1, h+1)];
                current->top_front_right    = &corners[getCornerIndex(w+1, d+1, h+1)];
            }
        }
    }
}


size_t Grid::getCornerIndex(size_t const& w, size_t const& d, size_t const& h) const {
    return w + d * (width + 1) + h * (width + 1) * (depth + 1);
}

size_t Grid::getIndex(size_t const& w, size_t const& d, size_t const& h) const{
    return w + d*width + h*width*depth;
}

void Grid::setGridWidth(int const& newWidth){
    if (newWidth == this->width || newWidth <= 0) return;
    this->width = std::min(newWidth, MAX_GRID_SIZE);
    return;
}

void Grid::setGridHeight(int const& newHeight){
    if (newHeight == this->height || newHeight <= 0) return;
    this->height = std::min(newHeight, MAX_GRID_SIZE);
    return;
}

void Grid::setGridDepth(int const& newDepth){
    if (newDepth == this->depth || newDepth <= 0) return;
    this->depth = std::min(newDepth, MAX_GRID_SIZE);
    return;
}

void Grid::addCellFlow(size_t const& cell, enum_flow const& which, double const& addOnVal){
    if(cell < 0 || cell >= cells.size()) return;
    cells[cell].addFlow(which, addOnVal);
    return;
}
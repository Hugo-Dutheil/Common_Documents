#include "grid.h"

#define MAX_GRID_SIZE 1000

Grid::Grid(QObject* parent): QObject(parent){}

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
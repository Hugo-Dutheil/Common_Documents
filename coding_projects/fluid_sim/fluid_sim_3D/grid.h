#ifndef GRID_H
#define GRID_H

#include "vector3d.h"
#include <vector>
#include <QObject>
#include "cell.h"
#include <vector>

class Grid : public QObject
{
    Q_OBJECT
    Q_PROPERTY(int width READ getGridWidth WRITE setGridWidth NOTIFY gridWidthChanged)
    Q_PROPERTY(int height READ getGridHeight WRITE setGridHeight NOTIFY gridHeightChanged)
    Q_PROPERTY(int depth READ getGridDepth WRITE setGridDepth NOTIFY gridDepthChanged)

public:
    explicit Grid(QObject* parent = nullptr);

    int getGridWidth() const {return width;}
    int getGridHeight() const {return height;}
    int getGridDepth() const {return depth;}
    void instantiateCells();
    const std::vector<Cell>& getCells() const {return cells;}
    size_t getIndex(size_t const& w, size_t const& d, size_t const& h) const;
    size_t getCornerIndex(size_t const& w, size_t const& d, size_t const& h) const;
    void addCellFlow(size_t const& cell, enum_flow const& which, double const& addOnVal);

public slots:
    void setGridWidth(int const& newWidth);
    void setGridHeight(int const& newHeight);
    void setGridDepth(int const& newDepth);

signals:
    void gridWidthChanged();
    void gridHeightChanged();
    void gridDepthChanged();

private:
    int width = 10;
    int height = 10;
    int depth = 10;

    std::vector<Cell> cells;
    std::vector<Vector3D> corners;
};

#endif // GRID_H

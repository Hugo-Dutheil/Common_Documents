#ifndef GRID_H
#define GRID_H

#include "vector3d.h"
#include <array>
#include <QObject>

class Grid : public QObject
{
    Q_OBJECT
    Q_PROPRETY(int width READ getGridWidth WRITE setGridWidth NOTIFY gridWidthChanged)
    Q_PROPRETY(int height READ getGridHeight WRITE setGridHeight NOTIFY gridHeightChanged)

public:
    explicit Grid(QObject* parent = nullptr);

    int getGridWidth() const {return width;}
    int getGridHeight() const {return height;}

public slots:
    void setGridWith(int const& newWidth);
    void setGridHeight(int const& newHeight);

signals:
    void gridWidthChanged();
    void gridHeightChanged();

private:
    int width = 10;
    int height = 10;
};

#endif // GRID_H

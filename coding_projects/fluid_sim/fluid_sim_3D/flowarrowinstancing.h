#ifndef FLOWARROWINSTANCING_H
#define FLOWARROWINSTANCING_H

#include <QQuick3DInstancing>
#include "grid.h"

class FlowArrowInstancing : public QQuick3DInstancing
{
    Q_OBJECT
    QML_ELEMENT

    Q_PROPERTY(Grid *grid READ grid WRITE setGrid NOTIFY gridChanged)
    Q_PROPERTY(float minMagnitude READ minMagnitude WRITE setMinMagnitude NOTIFY minMagnitudeChanged)
    Q_PROPERTY(float magnitudeScale READ magnitudeScale WRITE setMagnitudeScale NOTIFY magnitudeScaleChanged)
    Q_PROPERTY(float cellSize READ cellSize WRITE setCellSize NOTIFY cellSizeChanged)

public:
    explicit FlowArrowInstancing(QQuick3DObject *parent = nullptr);

    Grid *grid() const { return m_grid; }
    void setGrid(Grid *g);

    float minMagnitude() const { return m_minMagnitude; }
    void setMinMagnitude(float v);

    float magnitudeScale() const { return m_magnitudeScale; }
    void setMagnitudeScale(float v);

    float cellSize() const { return m_cellSize; }
    void setCellSize(float v);

    // Call this after the simulation updates flow values to force a rebuild.
    Q_INVOKABLE void refresh();

protected:
    QByteArray getInstanceBuffer(int *instanceCount) override;

signals:
    void gridChanged();
    void minMagnitudeChanged();
    void magnitudeScaleChanged();
    void cellSizeChanged();

private:
    Grid *m_grid = nullptr;
    float m_minMagnitude = 0.001f;
    float m_magnitudeScale = 1.0f;
    float m_cellSize = 1.0f;
};

#endif // FLOWARROWINSTANCING_H
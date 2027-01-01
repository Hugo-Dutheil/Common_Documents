#include "flowarrowinstancing.h"
#include <QVector3D>
#include <QQuaternion>
#include <cmath>
#include <QRandomGenerator>

FlowArrowInstancing::FlowArrowInstancing(QQuick3DObject *parent)
    : QQuick3DInstancing(parent)
{
}

void FlowArrowInstancing::setGrid(Grid *g)
{
    qInfo() << "Called grid instantiator\n" << g;
    if (m_grid == g){
        qInfo() << "Same grid\n";
        return;
    }
    if (m_grid != nullptr){
        qInfo() << "different grid\n";
        disconnect(m_grid, nullptr, this, nullptr);
    }

    qInfo() << "assigning\n" << m_grid;
    m_grid = g;
    qInfo() << "continuing \n" << m_grid;
    if (m_grid != nullptr) {
        qInfo() << "Connecting methods \n";
        connect(m_grid, &Grid::gridWidthChanged, this, &FlowArrowInstancing::refresh);
        connect(m_grid, &Grid::gridHeightChanged, this, &FlowArrowInstancing::refresh);
        connect(m_grid, &Grid::gridDepthChanged, this, &FlowArrowInstancing::refresh);
    }
    emit gridChanged();
    refresh();
}

void FlowArrowInstancing::setMinMagnitude(float v)
{
    qInfo() << "Min mag instantiator\n";
    if (qFuzzyCompare(m_minMagnitude, v))
        return;
    m_minMagnitude = v;
    emit minMagnitudeChanged();
    refresh();
}

void FlowArrowInstancing::setMagnitudeScale(float v)
{
    qInfo() << "mag instantiator\n";
    if (qFuzzyCompare(m_magnitudeScale, v))
        return;
    m_magnitudeScale = v;
    emit magnitudeScaleChanged();
    refresh();
}

void FlowArrowInstancing::setCellSize(float v)
{
    if (qFuzzyCompare(m_cellSize, v))
        return;
    m_cellSize = v;
    emit cellSizeChanged();
    refresh();
}

void FlowArrowInstancing::refresh()
{
    qInfo() << "Refreashing Table\n";
    //TODO: Remove this later

    // Randomize flow
    for(size_t i = 0; i < m_grid->getCells().size(); ++i){
        double flow = QRandomGenerator::global()->generateDouble() -0.5;
        int dir = QRandomGenerator::global()->bounded(0,5);
        m_grid->addCellFlow(i, enum_flow(dir), flow);
    }

    /////////////////////////
    if (m_grid != nullptr) markDirty();
}

QByteArray FlowArrowInstancing::getInstanceBuffer(int *instanceCount)
{
    qInfo() << "Grid dimensions:"
            << "Grid = " << m_grid;

    qInfo() << m_grid->getGridWidth()
            << m_grid->getGridHeight()
            << m_grid->getGridDepth();QByteArray buffer;
    if (!m_grid) {
        if (instanceCount)
            *instanceCount = 0;
        return buffer;
    }

    const int w = m_grid->getGridWidth();
    const int h = m_grid->getGridHeight();
    const int d = m_grid->getGridDepth();
    const auto &cells = m_grid->getCells();

    auto indexOf = [&](int x, int y, int z) {
        return x + y * w + z * w * d;
    };

    int count = 0;

    struct FaceInfo {
        enum_flow flow;
        QVector3D axis;
        QVector3D offset;
    };

    const float half = m_cellSize * 0.5f;
    const FaceInfo faces[6] = {
        { enum_flow::right,  QVector3D(1, 0, 0),  QVector3D(half, 0, 0) },
        { enum_flow::left,   QVector3D(-1, 0, 0), QVector3D(-half, 0, 0) },
        { enum_flow::top,    QVector3D(0, 1, 0),  QVector3D(0, half, 0) },
        { enum_flow::bottom, QVector3D(0, -1, 0), QVector3D(0, -half, 0) },
        { enum_flow::front,  QVector3D(0, 0, 1),  QVector3D(0, 0, half) },
        { enum_flow::back,   QVector3D(0, 0, -1), QVector3D(0, 0, -half) },
    };

    for (int z = 0; z < d; ++z) {
        for (int y = 0; y < h; ++y) {
            for (int x = 0; x < w; ++x) {
                qInfo() << "Looking at cell " << indexOf(x, y, z) << "\n";
                Cell cell = cells[size_t(indexOf(x, y, z))];
                if (cell.getIsWall())
                    continue;

                const QVector3D cellCenter(
                    (x - w / 2.0f) * m_cellSize,
                    (y - h / 2.0f) * m_cellSize,
                    (z - d / 2.0f) * m_cellSize);

                for (const FaceInfo &face : faces) {
                    double magnitude = cell.getFlow(face.flow);
                    if (std::fabs(magnitude) < m_minMagnitude)
                        continue;

                    // Negative flow flips the arrow to point the other way
                    // along the face's axis; magnitude scales its length.
                    bool negative = magnitude < 0.0;
                    float length = float(std::fabs(magnitude)) * m_magnitudeScale;
                    if (length <= 0.0f)
                        continue;

                    QVector3D pos = cellCenter + face.offset;
                    QVector3D worldAxis = negative ? -face.axis : face.axis;

                    QQuaternion rotation = QQuaternion::rotationTo(QVector3D(0, 0, 1), worldAxis);
                    QVector3D euler = rotation.toEulerAngles();

                    QVector3D scale(1.0f, 1.0f, length);

                    auto entry = calculateTableEntry(pos, scale, euler, QColor(Qt::white));
                    buffer.append(reinterpret_cast<const char *>(&entry), sizeof(entry));
                    ++count;
                }
            }
        }
    }
    qInfo() << "Generated arrows:" << count;
    qInfo() << "Buffer size:" << buffer.size();
    qInfo() << "Bytes per instance:"
            << (count > 0 ? buffer.size() / count : 0);
    if (instanceCount)
        *instanceCount = count;
    return buffer;
}
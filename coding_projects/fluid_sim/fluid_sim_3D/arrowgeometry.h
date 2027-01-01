#ifndef ARROWGEOMETRY_H
#define ARROWGEOMETRY_H

#include <QQuick3DGeometry>

// A simple unit arrow mesh (cylinder shaft + cone head), pointing along +Z,
// running from z = 0 (tail) to z = 1 (tip). It is meant to be scaled
// per-instance via QQuick3DInstancing (see FlowArrowInstancing) so its
// local Z scale encodes the flow magnitude on a given cell face, while X/Y
// scale can stay at 1 (or be used to thin/fatten the arrow).
class ArrowGeometry : public QQuick3DGeometry
{
    Q_OBJECT
    QML_ELEMENT

    Q_PROPERTY(int segments READ segments WRITE setSegments NOTIFY segmentsChanged)
    Q_PROPERTY(float shaftRadius READ shaftRadius WRITE setShaftRadius NOTIFY shaftRadiusChanged)
    Q_PROPERTY(float headRadius READ headRadius WRITE setHeadRadius NOTIFY headRadiusChanged)
    Q_PROPERTY(float headLength READ headLength WRITE setHeadLength NOTIFY headLengthChanged)

public:
    explicit ArrowGeometry(QQuick3DObject *parent = nullptr);

    int segments() const { return m_segments; }
    void setSegments(int s);

    float shaftRadius() const { return m_shaftRadius; }
    void setShaftRadius(float r);

    float headRadius() const { return m_headRadius; }
    void setHeadRadius(float r);

    // Fraction of the total unit length (0..1) taken up by the cone head.
    float headLength() const { return m_headLength; }
    void setHeadLength(float l);

signals:
    void segmentsChanged();
    void shaftRadiusChanged();
    void headRadiusChanged();
    void headLengthChanged();

private:
    void rebuildGeometry();

    int m_segments = 8;
    float m_shaftRadius = 0.035f;
    float m_headRadius = 0.09f;
    float m_headLength = 0.3f;
};

#endif // ARROWGEOMETRY_H
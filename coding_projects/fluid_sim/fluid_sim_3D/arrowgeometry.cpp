#include "arrowgeometry.h"
#include <QVector3D>
#include <QVector>
#include <cmath>

namespace {
struct Vertex
{
    QVector3D position;
    QVector3D normal;
};
}

ArrowGeometry::ArrowGeometry(QQuick3DObject *parent)
    : QQuick3DGeometry(parent)
{
    rebuildGeometry();
}

void ArrowGeometry::setSegments(int s)
{
    s = qMax(3, s);
    if (m_segments == s)
        return;
    m_segments = s;
    emit segmentsChanged();
    rebuildGeometry();
}

void ArrowGeometry::setShaftRadius(float r)
{
    if (qFuzzyCompare(m_shaftRadius, r))
        return;
    m_shaftRadius = r;
    emit shaftRadiusChanged();
    rebuildGeometry();
}

void ArrowGeometry::setHeadRadius(float r)
{
    if (qFuzzyCompare(m_headRadius, r))
        return;
    m_headRadius = r;
    emit headRadiusChanged();
    rebuildGeometry();
}

void ArrowGeometry::setHeadLength(float l)
{
    if (qFuzzyCompare(m_headLength, l))
        return;
    m_headLength = l;
    emit headLengthChanged();
    rebuildGeometry();
}

void ArrowGeometry::rebuildGeometry()
{
    clear();

    QVector<Vertex> verts;
    QVector<quint32> indices;

    const int seg = m_segments;
    const float shaftZ0 = 0.0f;
    const float shaftZ1 = 1.0f - m_headLength;
    const float headZ1 = 1.0f;

    auto ringIndex = [&](int ring, int i) { return quint32(ring * seg + i); };

    // Shaft: two rings (bottom + top of cylinder), sides only.
    int shaftBottomRing = verts.size() / seg; // = 0
    for (int i = 0; i < seg; ++i) {
        float t = float(i) / seg * 2.0f * float(M_PI);
        QVector3D n(std::cos(t), std::sin(t), 0.0f);
        verts.append({ QVector3D(n.x() * m_shaftRadius, n.y() * m_shaftRadius, shaftZ0), n });
    }
    int shaftTopRing = verts.size() / seg; // = 1
    for (int i = 0; i < seg; ++i) {
        float t = float(i) / seg * 2.0f * float(M_PI);
        QVector3D n(std::cos(t), std::sin(t), 0.0f);
        verts.append({ QVector3D(n.x() * m_shaftRadius, n.y() * m_shaftRadius, shaftZ1), n });
    }
    for (int i = 0; i < seg; ++i) {
        int i1 = (i + 1) % seg;
        quint32 a = ringIndex(shaftBottomRing, i);
        quint32 b = ringIndex(shaftBottomRing, i1);
        quint32 c = ringIndex(shaftTopRing, i);
        quint32 d = ringIndex(shaftTopRing, i1);
        indices << a << b << c;
        indices << b << d << c;
    }

    // Cone head: base ring (at the shaft/head shoulder) + one apex vertex
    // per segment (so each triangle can have its own outward-facing normal).
    int headBaseRing = verts.size() / seg;
    for (int i = 0; i < seg; ++i) {
        float t = float(i) / seg * 2.0f * float(M_PI);
        QVector3D n(std::cos(t), std::sin(t), 0.0f);
        verts.append({ QVector3D(n.x() * m_headRadius, n.y() * m_headRadius, shaftZ1), n });
    }
    int apexStart = verts.size();
    float slope = m_headRadius / qMax(0.0001f, (headZ1 - shaftZ1));
    for (int i = 0; i < seg; ++i) {
        float t = (float(i) + 0.5f) / seg * 2.0f * float(M_PI);
        QVector3D n(std::cos(t), std::sin(t), slope);
        n.normalize();
        verts.append({ QVector3D(0, 0, headZ1), n });
    }
    for (int i = 0; i < seg; ++i) {
        int i1 = (i + 1) % seg;
        quint32 a = ringIndex(headBaseRing, i);
        quint32 b = ringIndex(headBaseRing, i1);
        quint32 apex = quint32(apexStart + i);
        indices << a << b << apex;
    }

    QByteArray vertexData(reinterpret_cast<const char *>(verts.constData()),
                           verts.size() * int(sizeof(Vertex)));
    QByteArray indexData(reinterpret_cast<const char *>(indices.constData()),
                          indices.size() * int(sizeof(quint32)));

    setVertexData(vertexData);
    setStride(sizeof(Vertex));
    setIndexData(indexData);

    addAttribute(QQuick3DGeometry::Attribute::PositionSemantic, 0,
                 QQuick3DGeometry::Attribute::F32Type);
    addAttribute(QQuick3DGeometry::Attribute::NormalSemantic, sizeof(QVector3D),
                 QQuick3DGeometry::Attribute::F32Type);
    addAttribute(QQuick3DGeometry::Attribute::IndexSemantic, 0,
                 QQuick3DGeometry::Attribute::U32Type);

    setPrimitiveType(QQuick3DGeometry::PrimitiveType::Triangles);
    setBounds(QVector3D(-m_headRadius, -m_headRadius, 0.0f),
              QVector3D(m_headRadius, m_headRadius, 1.0f));

    update();
}
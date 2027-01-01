#ifndef CONSTANTS_H
#define CONSTANTS_H

#include "vector3d.h"

const Vector3D unitX = Vector3D(1, 0, 0);
const Vector3D unitY = Vector3D(0, 1, 0);
const Vector3D unitZ = Vector3D(0, 0, 1);

enum class enum_flow { left, right, top, bottom, front, back };
enum class enum_dir {x, y, z};

constexpr double nFaces = 6.; // Number of faces on a cube
#endif // CONSTANTS_H

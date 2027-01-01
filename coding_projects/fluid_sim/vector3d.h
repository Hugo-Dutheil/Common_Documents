#ifndef VECTOR3D_H
#define VECTOR3D_H

class Vector3D
{
public:
    explicit Vector3D(double const& _x, double const& _y, double const& _z);
    ~Vector3D() = default;
    Vector3D(Vector3D const& copy) = default;
    Vector3D(Vector3D&& copy) = default;

private:
    double x;
    double y;
    double z;

    Vector3D add(Vector3D const& other);
    Vector3D sub(Vector3D const& other);
    Vector3D mult(double const& factor);
    Vector3D div(double const& factor);
    double dot(Vector3D const& other);
    Vector3D cross(Vector3D const& other);
};

#endif // VECTOR3D_H

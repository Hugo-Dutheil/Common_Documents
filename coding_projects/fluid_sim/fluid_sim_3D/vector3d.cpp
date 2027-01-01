#include "vector3d.h"

Vector3D::Vector3D(double const& _x, double const& _y, double const& _z)
    : x(_x), y(_y), z(_z)
{}

Vector3D Vector3D::add(Vector3D const& other) const{
    return Vector3D(this->x + other.x, this->y + other.y, this->z + other.z);
}

Vector3D Vector3D::sub(Vector3D const& other) const{
    return Vector3D(this->x - other.x, this->y - other.y, this->z - other.z);
}

Vector3D Vector3D::mult(double const& factor) const{
    return Vector3D(factor*this->x, factor*this->y, factor*this->z);
}

Vector3D Vector3D::div(double const& factor) const{
    return this->mult(1./factor);
}

double Vector3D::dot(Vector3D const& other) const{
    return this->x*other.x + this->y*other.y + this->z*other.z;
}

Vector3D Vector3D::cross(Vector3D const& other) const{
    return Vector3D(
        this->y*other.z - this->z*other.y,
        this->z*other.x - this->x*other.z,
        this->x*other.y - this->y*other.x
        );
}
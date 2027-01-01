#ifndef VECTOR3D_H
#define VECTOR3D_H

class Vector3D
{
public:
    explicit Vector3D(double const& _x = 0, double const& _y = 0, double const& _z = 0);
    ~Vector3D() = default;
    Vector3D(Vector3D const& copy) = default;
    Vector3D(Vector3D&& copy) = default;

    Vector3D add(Vector3D const& other) const;
    Vector3D sub(Vector3D const& other) const;
    Vector3D mult(double const& factor) const;
    Vector3D div(double const& factor) const;
    double dot(Vector3D const& other) const;
    Vector3D cross(Vector3D const& other) const;



    Vector3D operator+(Vector3D const& second) const{
        return this->add(second);
    }

    Vector3D operator-(Vector3D const& second) const{
        return this->sub(second);
    }

    Vector3D operator*(double const& factor) const{
        return this->mult(factor);
    }

    Vector3D operator/(double const& factor) const{
        return this->div(factor);
    }

    double operator*(Vector3D const& second) const{
        return this->dot(second);
    }

    Vector3D operator^(Vector3D const& second) const{
        return this->cross(second);
    }

    void operator+=(Vector3D const& second) {
        this->x += second.x;
        this->y += second.y;
        this->z += second.z;
        return;
    }

    void operator-=(Vector3D const& second) {
        this->x -= second.x;
        this->y -= second.y;
        this->z -= second.z;
        return;
    }

    void operator*=(double const& factor) {
        this->x *= factor;
        this->y *= factor;
        this->z *= factor;
        return;
    }

    void operator/=(double const& factor) {
        this->x /= factor;
        this->y /= factor;
        this->z /= factor;
        return;
    }

    void operator^=(Vector3D const& other) {
        this->x = this->y*other.z - this->z*other.y;
        this->y = this->z*other.x - this->x*other.z;
        this->z = this->x*other.y - this->y*other.x;
        return;
    }
private:
    double x;
    double y;
    double z;
};

#endif // VECTOR3D_H

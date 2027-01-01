import QtQuick
import QtQuick.Layouts
import QtQuick.Controls.Basic
import QtQuick3D
import QtQuick3D.Helpers
import fluid_sim_3D

ApplicationWindow {
    id: window

    width: 1920
    height: 1080
    minimumWidth: 200
    minimumHeight: 250
    visible: true


    Component.onCompleted: {
        console.log("######## START OF LOGGING ##########")
        console.log("grid =", grd)
        console.log("grid length =", grd.height)
        console.log("grid width =", grd.width)
        console.log("grid  depth =", grd.depth)
    }

    ProceduralMesh {
        id: cubeWireFrameGeometry

        primitiveMode: ProceduralMesh.Lines

        positions: [
            // Bottom
            Qt.vector3d(-0.5, -0.5, -0.5), // 0
            Qt.vector3d( 0.5, -0.5, -0.5), // 1
            Qt.vector3d( 0.5, -0.5,  0.5), // 2
            Qt.vector3d(-0.5, -0.5,  0.5), // 3

            // Top
            Qt.vector3d(-0.5,  0.5, -0.5), // 4
            Qt.vector3d( 0.5,  0.5, -0.5), // 5
            Qt.vector3d( 0.5,  0.5,  0.5), // 6
            Qt.vector3d(-0.5,  0.5,  0.5)  // 7
        ]

        indexes: [
            // Bottom
            0, 1,
            1, 2,
            2, 3,
            3, 0,

            // Top
            4, 5,
            5, 6,
            6, 7,
            7, 4,

            // Vertical edges
            0, 4,
            1, 5,
            2, 6,
            3, 7
        ]
    }

    RowLayout {
        id: mainLayout
        anchors.fill: parent
        spacing: 10

        ColumnLayout {
            Layout.preferredWidth: parent.width * 0.1
            Layout.fillHeight: true

            SpinBox {
                from: 5
                to: 100
                value: grd.width

                onValueModified: {
                    grd.width = value
                }
            }

            SpinBox {
                from: 5
                to: 100
                value: grd.height

                onValueModified: {
                    grd.height = value
                }
            }

            SpinBox {
                from: 5
                to: 100
                value: grd.depth

                onValueModified: {
                    grd.depth = value
                }
            }

            Button {
                text: "test flow"
                onClicked:  flowArrows.refresh()
            }
        }

        View3D {
            id: mainView
            Layout.fillWidth: true
            Layout.fillHeight: true

            camera: camera

            environment: SceneEnvironment {
                backgroundMode: SceneEnvironment.Color
                clearColor: "black"
            }

            PerspectiveCamera {
                id: camera

                position: Qt.vector3d(0, 0, 25)

                clipNear: 0.1
                clipFar: 10000
            }

            DirectionalLight {
                eulerRotation.x: -45
                eulerRotation.y: -45
            }

            WasdController {
                controlledObject: camera
                speed: 0.1
            }


            Node {
                id: gridNode

                // Only the grid-cell geometry is repeated.
                Repeater3D {
                    id: modelRepeater

                    model: (grd.width + 1)
                           * grd.height
                           * (grd.depth + 1)

                    Model {
                        geometry: cubeWireFrameGeometry

                        property int x: index % (grd.width + 1)
                        property int y: Math.floor(
                                            index / ((grd.width + 1) * (grd.depth + 1))
                                            )
                        property int z: Math.floor(index / (grd.width + 1))
                                        % (grd.depth + 1)

                        position: Qt.vector3d(
                                      x - grd.width / 2,
                                      y - grd.height / 2,
                                      z - grd.depth / 2
                                      )

                        materials: DefaultMaterial {
                            diffuseColor: "gray"
                            lighting: DefaultMaterial.NoLighting
                        }
                    }
                }

                Model {
                    id: arrowModel

                    geometry: ArrowGeometry {
                        shaftRadius: 0.03
                        headRadius: 0.08
                        headLength: 0.35
                    }

                    instancing: FlowArrowInstancing {
                        id: flowArrows

                        grid: grd
                        minMagnitude: 0.001
                        magnitudeScale: 1.0
                        cellSize: 1.0
                    }

                    materials: DefaultMaterial {
                        diffuseColor: "orange"
                        lighting: DefaultMaterial.NoLighting
                    }
                }
            }
        }
    }
}

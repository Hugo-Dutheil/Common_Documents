#include <QGuiApplication>
#include <QQmlApplicationEngine>
#include <QQmlContext>
#include <QDebug>
#include <cstdio>
#include "grid.h"

int main(int argc, char *argv[])
{
    QGuiApplication app(argc, argv);

    QQmlApplicationEngine engine;

    Grid grid = Grid();
    qInfo() << "Grid constructed, width = " << grid.getGridWidth();
    engine.rootContext()->setContextProperty("grd", &grid);
    qInfo() << "context property set";

    QObject::connect(&engine, &QQmlApplicationEngine::objectCreationFailed,
                     &app, []() { QCoreApplication::exit(-1); },
                     Qt::QueuedConnection);
    engine.loadFromModule("fluid_sim_3D", "Main");


    return QGuiApplication::exec();
}

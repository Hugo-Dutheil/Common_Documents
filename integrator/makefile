CXX = g++
CC  = $(CXX)

CXXFLAGS = -std=c++20  # C++11, ou autre suivant vos préférences

# Partie commentée : choisissez les options que vous voulez avoir
#                    en décommentant la/les lignes correspondantes
#
CXXFLAGS += -pedantic -Wall       # pour les purs et durs
CXXFLAGS += -g                  # pour debugger
# CXXFLAGS += -O2                 # pour optimiser la vitesse

all:: main

main.o : main.cc tokenization.hpp parser.hpp

main : main.o

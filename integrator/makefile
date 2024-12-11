CXX = g++
CC  = $(CXX)

CXXFLAGS = -std=c++23  # C++11, ou autre suivant vos préférences

# Partie commentée : choisissez les options que vous voulez avoir
#                    en décommentant la/les lignes correspondantes
#
# CXXFLAGS += -pedantic -Wall       # pour les purs et durs
CXXFLAGS += -g                  # pour debugger
CXXFLAGS += -O2                 # pour optimiser la vitesse

binaries=main

all: clean $(binaries)

customMath.o: customMath.cpp customMath.hpp constants.hpp

parser.o: parser.cc parser.hpp tokenization.hpp TokensToFunc.hpp tokenToC.hpp node.hpp

tokenToC.o: tokenToC.cpp tokenToC.hpp node.hpp tokenization.hpp TokensToFunc.hpp constants.hpp parser.hpp

main.o: main.cc tokenization.hpp parser.hpp constants.hpp

main: main.o tokenToC.o customMath.o parser.o

.PHONY: clean
clean:
	rm -f $(binaries) *.o

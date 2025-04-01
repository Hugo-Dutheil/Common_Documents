CXX = g++
CC  = $(CXX)

CXXFLAGS = -std=c++23  # C++11, ou autre suivant vos préférences

# Partie commentée : choisissez les options que vous voulez avoir
#                    en décommentant la/les lignes correspondantes
#
# CXXFLAGS += -pedantic -Wall       # pour les purs et durs
CXXFLAGS += -g                  # pour debugger
CXXFLAGS += -O2                 # pour optimiser la vitesse

main_binaries=main
output_binaries=outputFile

all: $(main_binaries)

customVector.o: customVector.cc customVector.hpp constants.hpp

customMath.o: customMath.cpp customMath.hpp constants.hpp

tokenToC.o: tokenToC.cpp tokenToC.hpp node.hpp tokenization.hpp TokensToFunc.hpp constants.hpp parser.hpp

main.o: main.cc tokenization.hpp parser.hpp constants.hpp

main: main.o tokenToC.o customMath.o customVector.o

outputFile.o: outputFile.cc customMath.hpp

outputFile: outputFile.o customMath.o

.PHONY: clean
clean:
	rm -f $(main_binaries) *.o
	rm -f $(output_binaries) *.o

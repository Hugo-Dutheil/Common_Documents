INC_DIR	:= inc
SRC_DIR	:= src
OBJ_DIR	:= obj
BIN_DIR	:= bin
OUT_DIR := cpp_output


CC				:= g++
CPPFLAGS	:= -I$(INC_DIR)
CXXFLAGS	:= -std=c++23 -g -O2 -MMD -MP
LDLIBS		:= -lm

EXE	:= $(BIN_DIR)/main
SRC	:= $(wildcard $(SRC_DIR)/*.cc)
OBJ	:= $(SRC:$(SRC_DIR)/%.cc=$(OBJ_DIR)/%.o)
OUT := $(OUT_DIR)/outputFile

.PHONY: all clean

all: $(EXE)

$(EXE): $(OBJ) | $(BIN_DIR)
	$(CC) $^ $(LDLIBS) -o $@

$(OBJ_DIR)/%.o: $(SRC_DIR)/%.cc | $(OBJ_DIR)
	$(CC) $(CPPFLAGS) $(CXXFLAGS) -c $< -o $@

$(BIN_DIR) $(OBJ_DIR) $(OUT_DIR):
	mkdir -p $@

$(OUT_DIR)/outputFile.o: $(OUT_DIR)/outputFile.cc
	$(CC) $(CPPFLAGS) $(CXXFLAGS) -c $< -o $@

$(OUT_DIR)/outputFile: $(OUT_DIR)/outputFile.o $(OBJ_DIR)/customMath.o

output: $(OUT)

clean:
	@$(RM) -rv $(BIN_DIR) $(OBJ_DIR)

-include $(OBJ:.o=.d)

#!/bin/bash

export CUR_DIR=.

export LIB_DIR=$CUR_DIR/lib/linux

export SFML_PATH=$LIB_DIR/sfml

export CSFML_PATH=$LIB_DIR/csfml

export LIBS_PATH="$SFML_PATH:$CSFML_PATH"

export PATH="$LIBS_PATH:$PATH"

export LD_LIBRARY_PATH="$LIBS_PATH:$LD_LIBRARY_PATH"

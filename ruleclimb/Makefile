# make        -> multi-threaded build (OpenMP). On macOS the newest Homebrew g++-N is used, since Apple clang
#                has no OpenMP; without it, clang with Homebrew libomp; without either, a single-threaded build.
# make nomp   -> single-threaded build with any C++17 compiler (e.g. Apple clang)
SRC   = rulesearch.cpp
FLAGS = -O2 -march=native -std=c++17
ifeq ($(origin CXX),default)
  CXX := $(lastword g++ $(shell ls /opt/homebrew/bin/g++-[0-9]* /usr/local/bin/g++-[0-9]* 2>/dev/null | sort -t- -k2 -n))
endif

OMP := -fopenmp
ifneq ($(shell echo 'int main(){}' | $(CXX) -fopenmp -x c++ - -o /dev/null 2>/dev/null && echo ok),ok)
  LIBOMP := $(shell brew --prefix libomp 2>/dev/null)
  ifneq ($(wildcard $(LIBOMP)/include/omp.h),)
    OMP := -Xpreprocessor -fopenmp -I$(LIBOMP)/include -L$(LIBOMP)/lib -lomp
  else
    OMP :=
  endif
endif

rulesearch: $(SRC)
ifeq ($(OMP),)
	@echo "warning: $(CXX) has no OpenMP and no Homebrew libomp was found: building single-threaded" \
	      "(brew install libomp, or install g++, for threads)"
endif
	$(CXX) $(FLAGS) $(OMP) -o $@ $(SRC)

nomp: $(SRC)
	$(CXX) $(FLAGS) -o rulesearch $(SRC)

.PHONY: nomp

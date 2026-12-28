"""Compile and run the Qt-independent training parameter regression."""
import pathlib
import shutil
import subprocess
import tempfile
import unittest


class TrainingBatchTest(unittest.TestCase):
    def test_training_batch(self):
        compiler = shutil.which("c++")
        if not compiler:
            self.skipTest("C++ compiler is not available")
        root = pathlib.Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            src = pathlib.Path(tmp) / "batch.cpp"
            executable = pathlib.Path(tmp) / "batch"
            src.write_text(r'''
#include "TrainingBatch.h"
#include <cassert>
#include <limits>
int main() {
    assert(trainingBatchSize(0, 0, 16, 1000) == 0);
    assert(trainingBatchSize(3, 2, 16, 1000) == 0);
    assert(trainingBatchSize(3, 3, 0, 1000) == 0);
    assert(trainingBatchSize(3, 3, -1, 1000) == 0);
    assert(trainingBatchSize(3, 3, 16, 0) == 0);
    assert(trainingBatchSize(3, 3, 16, -1) == 0);
    assert(trainingBatchSize(3, 3, 16, 1) == 3);
    assert(trainingBatchSize(64, 64, 16, 1) == 16);
    assert(trainingBatchSize(std::numeric_limits<std::size_t>::max(),
                             std::numeric_limits<std::size_t>::max(), 16, 1) == 16);
}
''')
            subprocess.run([compiler, "-std=c++14", "-Wall", "-Wextra", "-Werror",
                            "-I", str(root / "source/AI"), str(src), "-o", str(executable)],
                           check=True)
            subprocess.run([str(executable)], check=True)

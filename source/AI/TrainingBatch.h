#ifndef TRAINING_BATCH_H
#define TRAINING_BATCH_H

#include <cstddef>

// Only train on a matched, nonempty sample set with positive parameters.
inline int trainingBatchSize(std::size_t inputs, std::size_t outputs,
                             int requested, int epochs)
{
    if(inputs == 0 || inputs != outputs || requested <= 0 || epochs <= 0)
        return 0;
    return inputs < static_cast<std::size_t>(requested)
        ? static_cast<int>(inputs) : requested;
}

#endif

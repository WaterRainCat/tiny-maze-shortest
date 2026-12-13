# Idea
Flatten each maze with `#` row separators, so BFS neighbours are `p±1`, `p±(C+1)` and never wrap.
List-as-queue BFS from `S`; first pop of `E` is the shortest distance, otherwise `-1`.
